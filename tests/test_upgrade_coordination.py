"""Only synthetic workspaces. No external PDF or model is needed."""
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier, Event
from time import monotonic, sleep
from types import SimpleNamespace

import pytest

from scholar_graph.errors import PipelineError
from scholar_graph.workspace import Workspace
from scholar_graph.workspace_tasks import TaskRunner


def test_concurrent_appends_and_retransmission(tmp_path):
    repository = SimpleNamespace(root=tmp_path)
    owner = Workspace(repository)
    owner.put('session', 's', {'id': 's', 'messages': []}, 'session_created')
    barrier = Barrier(12)

    def send(n):
        workspace = Workspace(repository)
        barrier.wait(timeout=10)
        workspace.append_message('s', {'question': str(n), 'request_id': str(n)})

    with ThreadPoolExecutor(max_workers=12) as pool:
        list(pool.map(send, [*range(10), 0, 0]))
    rows = owner.get_session('s')['messages']
    assert sorted(int(row['question']) for row in rows) == list(range(10))
    with pytest.raises(PipelineError):
        owner.append_message('s', {'question': 'other', 'request_id': '0'})


def wait_for(runner, identity, status):
    deadline = monotonic() + 8
    while monotonic() < deadline:
        if runner.get(identity)['status'] == status:
            return
        sleep(.02)
    pytest.fail(str(runner.get(identity)))


def test_live_worker_is_not_interrupted_by_second_worker(tmp_path):
    one, two = [TaskRunner(Workspace(SimpleNamespace(root=tmp_path))) for _ in range(2)]
    entered, release = Event(), Event()
    calls = []

    def handle(identity, params, runner):
        calls.append(identity)
        entered.set()
        assert release.wait(10)
        runner.progress(identity, 1, 1, 'ok')
        return {'succeeded_count': 1}

    one.handlers['test'] = two.handlers['test'] = handle
    try:
        item = one.submit('test', {'input': 1})
        assert entered.wait(5)
        two.start()
        assert two.get(item['id'])['status'] == 'running'
        with pytest.raises(PipelineError):
            two.retry(item['id'])
        assert two.submit('test', {'input': 1})['id'] == item['id']
        assert 'parameters' not in two.recent(1)[0]
        two.cancel(item['id'])
        release.set()
        wait_for(one, item['id'], 'cancelled')
        assert calls == [item['id']]
        with ThreadPoolExecutor(max_workers=2) as pool:
            retries = list(pool.map(lambda runner: runner.retry(item['id'])['id'], [one, two]))
        assert retries[0] == retries[1]
        wait_for(two, retries[0], 'completed')
        assert calls == [item['id'], retries[0]]
    finally:
        release.set()
        one.stop()
        two.stop()


def test_upload_spool_path_does_not_defeat_coalescing(tmp_path):
    from fastapi.testclient import TestClient
    from scholar_graph.api import create_app

    app = create_app(data_dir=tmp_path)
    runner = app.state.workspace_tasks
    entered, release = Event(), Event()
    calls = []

    def handle(identity, params, runner):
        calls.append(identity)
        entered.set()
        assert release.wait(10)
        return {'succeeded_count': 1}

    runner.handlers['upload'] = handle
    with TestClient(app) as client:
        def upload(content):
            response = client.post('/api/v2/uploads', files={'files': ('paper.pdf', content, 'application/pdf')})
            assert response.status_code == 202, response.text
            return response.json()['id']

        try:
            first = upload(b'synthetic 1')
            assert entered.wait(5)
            assert upload(b'synthetic 1') == first
            distinct = upload(b'synthetic 2')
            assert distinct != first
            assert len(list((tmp_path / '.task-inputs').glob('*/*.bin'))) == 2
        finally:
            release.set()
        wait_for(runner, distinct, 'completed')
        assert calls == [first, distinct]


def test_orphan_recovers_after_process_exit(tmp_path):
    import subprocess
    import sys
    from pathlib import Path

    script = """
import os, sys, threading
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, sys.argv[1])
from scholar_graph.workspace import Workspace
from scholar_graph.workspace_tasks import TaskRunner
runner = TaskRunner(Workspace(SimpleNamespace(root=Path(sys.argv[2]))))
def crash(identity, params, service):
    # Simulate abrupt process loss after claiming work.
    os._exit(77)
runner.handlers['probe'] = crash
runner.submit('probe', {})
threading.Event().wait(10)
"""
    backend = Path(__file__).resolve().parents[1] / 'backend'
    child = subprocess.run([sys.executable, '-B', '-c', script, str(backend), str(tmp_path)], timeout=20)
    assert child.returncode == 77
    runner = TaskRunner(Workspace(SimpleNamespace(root=tmp_path)))
    runner.handlers['probe'] = lambda *_: {'succeeded_count': 1}
    try:
        runner.start()
        item = runner.recent(1)[0]
        assert item['status'] == 'interrupted'
        retry = runner.retry(item['id'])
        wait_for(runner, retry['id'], 'completed')
    finally:
        runner.stop()
