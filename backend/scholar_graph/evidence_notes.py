"""Verified, immutable source snapshots and separately editable personal comments."""
import hashlib
import json
import re
from pypdf import PdfReader
from pypdf.errors import PdfReadError

from .api_transport import paginate
from .errors import PipelineError
from .evidence_location import evidence_location
from .pdf_files import PdfFiles, file_digest
from .validation import chunk_anchor
from .workspace import now

KIND = 'evidence_note'


class EvidenceNotes:
    def __init__(self, workspace):
        self.workspace = workspace

    def _source(self, paper_id, chunk_id, page, quote=None, cache=None):
        cache = cache if cache is not None else {}
        if paper_id not in cache:
            # Frozen chunks are also used by the existing reader evidence route.
            bundle = self.workspace.repository.paper(paper_id)
            paper = self.workspace.paper(paper_id)['paper']
            path = PdfFiles(self.workspace.root).locate(paper_id)
            if file_digest(path)[0] != bundle['paper_meta']['file_hash']:
                raise PipelineError('VALIDATION_ERROR', 'PDF 原件与解析来源不一致，未保存笔记。')
            try:
                with path.open('rb') as stream:
                    pages = len(PdfReader(stream).pages)
            except (PdfReadError, ValueError):
                raise PipelineError('VALIDATION_ERROR', 'PDF 原件无法读取，未保存笔记。')
            cache[paper_id] = (bundle, paper, pages)
        bundle, paper, pages = cache[paper_id]
        chunk = next((c for c in bundle['chunks'] if c['chunk_id'] == chunk_id), None)
        if chunk is None or chunk['paper_id'] != paper_id or chunk['page_number'] != page or page > pages:
            raise PipelineError('VALIDATION_ERROR', '原文段落与论文或页码不一致，未保存笔记。')
        location = evidence_location(chunk)
        if not chunk['text'].strip() or location['bbox'] is None:
            raise PipelineError('VALIDATION_ERROR', '该依据缺少原文文字或有效段落坐标，未保存笔记。')
        if quote is None:
            quote = chunk['text']
        else:
            # Match whitespace differences, but return the actual source substring.
            words = quote.split()
            hit = re.search(r'\s+'.join(re.escape(w) for w in words), chunk['text']) if words else None
            if hit is None:
                raise PipelineError('VALIDATION_ERROR', '引用文字不在该原文段落中，未保存笔记。')
            quote = hit.group()
        if len(quote) > 20000:
            raise PipelineError('VALIDATION_ERROR', '原文依据过长，请选择较短的引用段落。')
        return {'anchor': chunk_anchor(chunk), 'location': location, 'quote': quote,
                'chunk_sha256': hashlib.sha256(chunk['text'].encode()).hexdigest(),
                'file_sha256': bundle['paper_meta']['file_hash']}, paper

    def save(self, paper_id, chunk_id, page, quote=None, annotation='', group_id=None):
        source, paper = self._source(paper_id, chunk_id, page, quote)
        identity = 'note-' + hashlib.sha256(json.dumps(source, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        # One transaction also makes double-click/concurrent saves idempotent.
        with self.workspace.lock, self.workspace.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if group_id:
                from .research_groups import read_group
                group = read_group(db, group_id)
                if paper_id not in group['paper_ids']:
                    raise PipelineError('VALIDATION_ERROR', '该原文不在分组材料中，未保存笔记。')
            prior = db.execute('SELECT value FROM records WHERE kind=? AND id=?', (KIND, identity)).fetchone()
            if prior:
                if group_id:
                    from .research_groups import link_note
                    link_note(db, group_id, json.loads(prior[0]))
                return {'note': {**json.loads(prior[0]), 'source_available': True}, 'already_saved': True}
            timestamp = now()
            note = {'id': identity, 'schema_version': '1.0.0',
                    'paper': {key: paper[key] for key in ('id', 'title', 'authors', 'year', 'doi', 'arxiv_id', 'version')},
                    'source': source, 'annotation': annotation, 'created_at': timestamp,
                    'updated_at': timestamp, 'version': 1, 'human_review': 'unrecorded'}
            self._write(db, note, 'evidence_note_saved')
            if group_id:
                from .research_groups import link_note
                link_note(db, group_id, note)
        return {'note': {**note, 'source_available': True}, 'already_saved': False}

    @staticmethod
    def _write(db, note, action):
        raw = json.dumps(note, ensure_ascii=False, allow_nan=False)
        db.execute('INSERT OR REPLACE INTO records VALUES(?,?,?)', (KIND, note['id'], raw))
        db.execute('INSERT INTO audit(at,action,subject,value) VALUES(?,?,?,?)',
                   (now(), action, note['id'], raw))

    def edit(self, identity, annotation, expected_version):
        with self.workspace.lock, self.workspace.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT value FROM records WHERE kind=? AND id=?', (KIND, identity)).fetchone()
            if row is None:
                raise PipelineError('PAPER_NOT_FOUND', '没有找到这条证据笔记。')
            note = json.loads(row[0])
            if note['version'] != expected_version:
                raise PipelineError('VALIDATION_ERROR', '批注已在其他页面更新，请刷新笔记后再编辑。')
            note.update(annotation=annotation, updated_at=now(), version=note['version'] + 1)
            self._write(db, note, 'evidence_note_annotation_edited')
        return self._availability(note, {})

    def _availability(self, note, cache):
        try:
            anchor = note['source']['anchor']
            current, _ = self._source(anchor['paper_id'], anchor['chunk_id'], anchor['page_number'],
                                      note['source']['quote'], cache)
            available = current == note['source']
        except PipelineError:
            available = False
        return {**note, 'source_available': available,
                'source_status': '原文可定位 · 段落' if available else '来源不可用或已变化，不能作为有效依据导出'}

    def select(self, paper_id=None, order='newest', verify=True, note_ids=None):
        values = [n for n in self.workspace.all(KIND) if (paper_id is None or n['paper']['id'] == paper_id)
                  and (note_ids is None or n['id'] in note_ids)]
        if order == 'paper':
            values.sort(key=lambda n: ((n['paper']['title'] or n['paper']['id']).casefold(), n['created_at'], n['id']))
        else:
            values.sort(key=lambda n: (n['created_at'], n['id']), reverse=order == 'newest')
        if verify:
            cache = {}
            values = [self._availability(n, cache) for n in values]
        return values

    def listing(self, paper_id, order, page, page_size, note_ids=None):
        values = self.select(paper_id, order, verify=False, note_ids=note_ids)
        result = paginate(values, page, page_size)
        cache = {}
        result['items'] = [self._availability(n, cache) for n in result['items']]
        return result

    def papers(self, note_ids=None):
        grouped = {}
        for note in self.select(verify=False, note_ids=note_ids):
            paper = note['paper']
            item = grouped.setdefault(paper['id'], {'paper_id': paper['id'], 'title': paper['title'], 'count': 0})
            item['count'] += 1
        return {'items': sorted(grouped.values(), key=lambda p: (p['title'] or p['paper_id']).casefold())}
