"""Topic collections with independent question sessions and shared evidence-note links."""
import hashlib
import json
import uuid

from .api_transport import paginate
from .errors import PipelineError
from .workspace import now

KIND = 'research_group'
NOTE_LINK = 'group_note'


def read_group(db, identity):
    row = db.execute('SELECT value FROM records WHERE kind=? AND id=?', (KIND, identity)).fetchone()
    if not row:
        raise PipelineError('PAPER_NOT_FOUND', '没有找到该研究分组。')
    return json.loads(row[0])


def link_note(db, group_id, note):
    group = read_group(db, group_id)
    if note['paper']['id'] not in group['paper_ids']:
        raise PipelineError('VALIDATION_ERROR', '该笔记的论文不在分组材料中，请先添加论文。')
    value = dict(group_id=group_id, note_id=note['id'], paper_id=note['paper']['id'], created_at=now())
    db.execute('INSERT OR IGNORE INTO records VALUES(?,?,?)',
               (NOTE_LINK, group_id + ':' + note['id'], json.dumps(value, ensure_ascii=False)))


class ResearchGroups:
    def __init__(self, workspace):
        self.workspace = workspace

    @staticmethod
    def write(db, group):
        db.execute('INSERT OR REPLACE INTO records VALUES(?,?,?)', (KIND, group['id'], json.dumps(group, ensure_ascii=False)))
        db.execute('INSERT INTO audit(at,action,subject,value) VALUES(?,?,?,?)',
                   (now(), 'research_group_saved', group['id'], json.dumps(group, ensure_ascii=False)))

    def get(self, identity):
        with self.workspace.lock, self.workspace.connect() as db:
            return read_group(db, identity)

    def validate_papers(self, ids):
        if len(ids) != len(set(ids)) or len(ids) > 10:
            raise PipelineError('VALIDATION_ERROR', '每个分组最多保存 10 篇不同论文，与现有问答范围一致。')
        for pid in ids:
            self.workspace.metadata(pid)

    def create(self, name, description, paper_ids):
        self.validate_papers(paper_ids)
        timestamp = now()
        group = dict(id='group-' + uuid.uuid4().hex, name=name, description=description,
                     paper_ids=paper_ids, sessions={}, version=1, created_at=timestamp, updated_at=timestamp)
        with self.workspace.lock, self.workspace.connect() as db:
            self.write(db, group)
        return group

    def update(self, identity, name, description, paper_ids, expected_version):
        self.validate_papers(paper_ids)
        with self.workspace.lock, self.workspace.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            group = read_group(db, identity)
            if group['version'] != expected_version:
                raise PipelineError('VALIDATION_ERROR', '分组已在其他页面更新，请刷新后再编辑。')
            group.update(name=name, description=description, paper_ids=paper_ids, version=group['version'] + 1, updated_at=now())
            self.write(db, group)
        return group

    def listing(self):
        groups = self.workspace.all(KIND)
        return {'items': sorted(groups, key=lambda g: (g['updated_at'], g['id']), reverse=True)}

    @staticmethod
    def session(db, group):
        if not group['paper_ids']:
            raise PipelineError('VALIDATION_ERROR', '请先为分组添加论文材料。')
        key = hashlib.sha256(json.dumps(sorted(group['paper_ids'])).encode()).hexdigest()
        identity = group['sessions'].get(key)
        if identity:
            row = db.execute('SELECT value FROM records WHERE kind=? AND id=?', ('session', identity)).fetchone()
            if row:
                return json.loads(row[0])
        identity = uuid.uuid4().hex
        value = dict(id=identity, paper_ids=group['paper_ids'][:], group_id=group['id'], created_at=now(), messages=[])
        db.execute('INSERT INTO records VALUES(?,?,?)', ('session', identity, json.dumps(value, ensure_ascii=False)))
        group['sessions'][key] = identity
        ResearchGroups.write(db, group)
        return value

    def open_session(self, identity):
        with self.workspace.lock, self.workspace.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            return self.session(db, read_group(db, identity))

    def question(self, identity, text, expected_paper_ids=None):
        with self.workspace.lock, self.workspace.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            group = read_group(db, identity)
            if expected_paper_ids is not None and set(expected_paper_ids) != set(group['paper_ids']):
                raise PipelineError('VALIDATION_ERROR', '分组材料已更新，请刷新后再提问。')
            session = self.session(db, group)
            value = dict(id='question-' + uuid.uuid4().hex, group_id=identity, text=text,
                         paper_ids=group['paper_ids'][:], session_id=session['id'], created_at=now())
            db.execute('INSERT INTO records VALUES(?,?,?)', ('group_question', value['id'], json.dumps(value, ensure_ascii=False)))
        return value

    def questions(self, identity, page, page_size):
        self.get(identity)
        values = [q for q in self.workspace.all('group_question') if q['group_id'] == identity]
        return paginate(sorted(values, key=lambda q: (q['created_at'], q['id']), reverse=True), page, page_size)

    def note_ids(self, identity):
        self.get(identity)
        return {v['note_id'] for v in self.workspace.all(NOTE_LINK) if v['group_id'] == identity}

    def attach(self, identity, note_id):
        from .evidence_notes import EvidenceNotes
        note = self.workspace.read('evidence_note', note_id)
        if not note:
            raise PipelineError('PAPER_NOT_FOUND', '没有找到该证据笔记。')
        if not EvidenceNotes(self.workspace)._availability(note, {})['source_available']:
            raise PipelineError('VALIDATION_ERROR', '笔记来源当前不可定位，未加入分组。')
        with self.workspace.lock, self.workspace.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            link_note(db, identity, note)
        return {'linked': True}

    def unlink(self, identity, note_id):
        with self.workspace.lock, self.workspace.connect() as db:
            read_group(db, identity)
            db.execute('DELETE FROM records WHERE kind=? AND id=?', (NOTE_LINK, identity + ':' + note_id))
        return {'unlinked': True, 'original_note_preserved': True}
