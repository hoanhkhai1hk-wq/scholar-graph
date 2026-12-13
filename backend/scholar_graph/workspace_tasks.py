"""Durable tasks with a single local execution slot per data directory."""
from contextlib import contextmanager, ExitStack
import json
import queue
import threading
import uuid

from .errors import PipelineError
from .tracking_state import operation_lock
from .workspace import now


ACTIVE = """SELECT value FROM records WHERE kind='task'
            AND json_extract(value, '$.status') IN ('queued','running','cancelling')"""


def _task(db, identity):
    row = db.execute("SELECT value FROM records WHERE kind='task' AND id=?", (identity,)).fetchone()
    if row is None:
        raise PipelineError('PAPER_NOT_FOUND', '任务不存在。')
    return json.loads(row[0])


def _write(db, task):
    text = json.dumps(task, ensure_ascii=False, allow_nan=False)
    db.execute("INSERT OR REPLACE INTO records VALUES ('task',?,?)", (task['id'], text))
    return text


def _public(task):
    return {k: v for k, v in task.items() if k != 'parameters'}


def _same_input(kind, left, right):
    if left == right:
        return True
    if kind != 'upload':
        return False
    # The same files arrive in a different private spool directory on a retry.
    # Old or incomplete uploads have no digest and must not be merged by name.
    def fingerprint(params):
        return [(item['filename'], item['sha256']) for item in params['files']]

    if not all(item.get('sha256') for params in (left, right) for item in params['files']):
        return False
    return fingerprint(left) == fingerprint(right)


class TaskRunner:
    def __init__(self, workspace):
        self.workspace = workspace
        self.handlers = {}
        self.queue = queue.Queue()
        self.thread = None
        self.stop_event = threading.Event()
        self.lock = threading.RLock()

    @contextmanager
    def _transaction(self):
        with self.workspace.lock, self.workspace.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            yield db

    @contextmanager
    def _slot(self):
        # Hold a kernel lock across the handler, never a SQLite write transaction.
        # Other HTTP workers can submit/cancel work while the handler is running.
        with ExitStack() as stack:
            try:
                stack.enter_context(operation_lock(self.workspace.root, 'workspace-worker'))
            except PipelineError:
                yield False
            else:
                yield True

    def _recover(self):
        # Only the current slot holder can know a running record is orphaned.
        queued = []
        with self._transaction() as db:
            for (text,) in db.execute(ACTIVE).fetchall():
                task = json.loads(text)
                if task['status'] == 'queued':
                    queued.append(task)
                else:
                    task.update(status='interrupted', finished_at=now(), error={
                        'error_code': 'INTERRUPTED', 'message': '服务重启中断了任务，输入已保留，可重试。', 'details': None})
                    _write(db, task)
        return sorted(queued, key=lambda item: item.get('created_at', ''))

    def start(self):
        with self.lock:
            if self.thread and self.thread.is_alive():
                return
            self.stop_event.clear()
            with self._transaction() as db:
                db.execute("""CREATE INDEX IF NOT EXISTS task_status ON records(
                    json_extract(value, '$.status')) WHERE kind='task'""")
                db.execute("""CREATE INDEX IF NOT EXISTS task_recent ON records(
                    json_extract(value, '$.created_at') DESC) WHERE kind='task'""")
            with self._slot() as acquired:
                if acquired:
                    for task in self._recover():
                        self.queue.put(task['id'])
            self.thread = threading.Thread(target=self._work, name='scholar-workspace-jobs', daemon=True)
            self.thread.start()

    def stop(self):
        self.stop_event.set()
        if self.thread:
            self.thread.join(timeout=1)

    def recent(self, limit):
        with self.workspace.lock, self.workspace.connect() as db:
            rows = db.execute("""SELECT value FROM records WHERE kind='task'
                ORDER BY json_extract(value, '$.created_at') DESC LIMIT ?""", (limit,))
            return [_public(json.loads(row[0])) for row in rows]

    def get(self, identity):
        with self.workspace.lock, self.workspace.connect() as db:
            return _public(_task(db, identity))

    def submit(self, kind, parameters, *, retry_of=None):
        if kind not in self.handlers:
            raise PipelineError('VALIDATION_ERROR', '该任务类型不可用。')
        self.start()
        with self._transaction() as db:
            if retry_of:
                prior = _task(db, retry_of)
                if prior.get('retry_id'):
                    return _public(_task(db, prior['retry_id']))
                if prior['status'] not in ('failed', 'partial', 'interrupted', 'cancelled'):
                    raise PipelineError('VALIDATION_ERROR', '该任务当前无需重试。')
            active = [json.loads(r[0]) for r in db.execute(ACTIVE)]
            for item in active:
                if item['kind'] == kind and item['status'] != 'cancelling' and _same_input(kind, item['parameters'], parameters):
                    if retry_of:
                        prior['retry_id'] = item['id']
                        _write(db, prior)
                    return _public(item)
            if len(active) >= 20:
                raise PipelineError('VALIDATION_ERROR', '待处理任务较多，请稍后重试。')
            identity = uuid.uuid4().hex
            value = {'id': identity, 'kind': kind, 'status': 'queued', 'created_at': now(), 'started_at': None,
                     'finished_at': None, 'cancel_requested': False, 'parameters': parameters,
                     'progress': {'completed_units': 0, 'total_units': None, 'label': '等待处理'}, 'result': None, 'error': None}
            text = _write(db, value)
            db.execute('INSERT INTO audit(at,action,subject,value) VALUES(?,?,?,?)',
                       (now(), 'task_submitted', identity, text))
            if retry_of:
                prior['retry_id'] = identity
                _write(db, prior)
        self.queue.put(identity)
        return _public(value)

    def update(self, identity, **changes):
        with self._transaction() as db:
            value = _task(db, identity)
            value.update(changes)
            _write(db, value)
            return value

    def progress(self, identity, completed, total, label):
        return self.update(identity, progress={'completed_units': completed, 'total_units': total, 'label': label})

    def cancelled(self, identity):
        return self.stop_event.is_set() or self.workspace.read('task', identity)['cancel_requested']

    def cancel(self, identity):
        with self._transaction() as db:
            value = _task(db, identity)
            if value['status'] == 'queued':
                value.update(status='cancelled', cancel_requested=True, finished_at=now())
            elif value['status'] in ('running', 'cancelling'):
                value.update(status='cancelling', cancel_requested=True)
            _write(db, value)
            return _public(value)

    def retry(self, identity):
        with self.workspace.lock, self.workspace.connect() as db:
            value = _task(db, identity)
        return self.submit(value['kind'], value['parameters'], retry_of=identity)

    def _execute(self, identity):
        with self._transaction() as db:
            task = _task(db, identity)
            if task['status'] != 'queued' or self.stop_event.is_set():
                return
            task.update(status='running', started_at=now())
            _write(db, task)
        try:
            result = self.handlers[task['kind']](identity, task['parameters'], self)
            status = ('partial' if result.get('failed_count', 0) and result.get('succeeded_count', 0)
                      else 'failed' if result.get('failed_count', 0) else 'completed')
            fields = {'result': result}
        except Exception as error:
            status = 'failed'
            fields = {'error': error.envelope() if isinstance(error, PipelineError) else {
                'error_code': 'INTERNAL_ERROR', 'message': '任务未完成，输入保留，可重试。', 'details': None}}
        with self._transaction() as db:
            task = _task(db, identity)
            if self.stop_event.is_set():
                status = 'interrupted'
            elif task['cancel_requested']:
                status = 'cancelled'
            task.update(status=status, finished_at=now(), **fields)
            _write(db, task)

    def _work(self):
        while not self.stop_event.is_set():
            try:
                identity = self.queue.get(timeout=.4)
            except queue.Empty:
                # Recover a submission that was committed before a worker exited.
                with self.workspace.lock, self.workspace.connect() as db:
                    if db.execute(ACTIVE + " LIMIT 1").fetchone() is None:
                        continue
                with self._slot() as acquired:
                    if acquired:
                        queued = self._recover()
                        if queued and queued[0]['kind'] in self.handlers:
                            self._execute(queued[0]['id'])
                continue
            try:
                while not self.stop_event.is_set():
                    with self._slot() as acquired:
                        if acquired:
                            self._execute(identity)
                            break
                    self.stop_event.wait(.1)
            finally:
                self.queue.task_done()
