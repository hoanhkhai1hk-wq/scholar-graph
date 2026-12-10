"""V2 reference acquisition; keep public-source provenance outside frozen records."""
from .arxiv_fetch import normalized_title, base_identity
from .errors import PipelineError
from .reference_identity import surnames
from .pdf_files import PdfFiles
from .atomic_io import windows_retry
import hashlib
import json
import os
from uuid import uuid4


def resolution_key(reference):
    fields = {k: reference.get(k) for k in ('title', 'authors', 'year', 'doi', 'arxiv_id')}
    return hashlib.sha256(json.dumps(fields, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def remember_resolution(fetcher, reference, result, *, provenance=None):
    """Bind the actual input citation to a successfully retained publication."""
    if not result['succeeded']:
        return
    paper = result['paper']
    PdfFiles(fetcher.repository.root).locate(paper['id'])
    folder = fetcher.repository.root / 'reference-resolutions'
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / (resolution_key(reference) + '.json')
    value = {'reference': reference, 'paper_id': paper['id'], 'file_hash': paper['file_hash'],
             'provenance': provenance or result.get('acquisition_evidence') or result.get('reference_resolution')}
    temporary = folder / (uuid4().hex + '.tmp')
    try:
        temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')
        windows_retry(lambda: os.replace(temporary, target))
    finally:
        temporary.unlink(missing_ok=True)


def cached_resolution(fetcher, reference):
    path = fetcher.repository.root / 'reference-resolutions' / (resolution_key(reference) + '.json')
    if not path.is_file():
        return None
    try:
        saved = json.loads(path.read_text(encoding='utf-8'))
        if resolution_key(saved['reference']) != resolution_key(reference):
            return None
        paper = fetcher.repository.paper(saved['paper_id'])['paper_meta']
        if saved['file_hash'] != paper['file_hash']:
            return None
        PdfFiles(fetcher.repository.root).locate(paper['id'])
        return {'succeeded': True, 'already_present': True, 'metadata': paper, 'paper': paper,
                'error': None, 'initial_parse_status': None, 'parse_status': None,
                'reference_resolution': {'method': 'retained_verified_reference_binding', 'provenance': saved['provenance']}}
    except (PipelineError, OSError, ValueError, KeyError, TypeError):
        return None


def fetch_arxiv_reference(fetcher, reference):
    result = fetcher.fetch(reference=reference)
    if result['succeeded'] or result['error']['error_code'] != 'PAPER_NOT_FOUND':
        return result
    title = reference.get('title')
    people = surnames(reference.get('authors') or [])
    # Identifiers remain authoritative, and ambiguous/anonymous citations stay unresolved.
    if reference.get('arxiv_id') or reference.get('doi') or not title or not people or not reference.get('year'):
        return result
    query = 'ti:"' + title.replace('"', '') + '"'
    try:
        candidates = fetcher.client.search(query, limit=5)
    except PipelineError:
        return result
    key = normalized_title(title)
    matches = [paper for paper in candidates if
        len(key) >= 20 and normalized_title(paper['title']).startswith(key)
        and paper['year'] == reference['year'] and surnames(paper['authors']) == people]
    if len(matches) != 1:
        return result
    resolved = fetcher.fetch_metadata(matches[0])
    resolved['reference_resolution'] = {'method':'unique_title_prefix_all_author_surnames_year',
        'source_title':title,'resolved_title':matches[0]['title'],'source_year':reference['year'],
        'matched_surnames':sorted(people),'candidate_count':len(candidates),
        'notice':'原参考文献标题为缩写；已以完整作者姓氏集合、年份和唯一标题前缀核对。原引用记录未改写。'}
    return resolved


def fetch_reference(fetcher, reference):
    sources = getattr(fetcher, 'public_references', None)
    if sources is None:
        return fetch_arxiv_reference(fetcher, reference)
    fetcher.repository.gate.record('ReferenceEntry', reference)
    cached = cached_resolution(fetcher, reference)
    if cached:
        return cached
    # Reusing a real retained publication avoids rate-limit/network failures for
    # papers already acquired. Never treat a catalog-only record as a PDF.
    matches = []
    for paper in fetcher.repository.papers():
        try:
            same_arxiv = (reference.get('arxiv_id') and paper.get('arxiv_id') and
                          base_identity(reference['arxiv_id']) == base_identity(paper['arxiv_id']))
        except PipelineError:
            same_arxiv = False  # The first source attempt will record the invalid identifier.
        same_doi = (reference.get('doi') and paper.get('doi') and
                    reference['doi'].casefold() == paper['doi'].casefold())
        same_title = (reference.get('title') and reference.get('year') and reference.get('authors') and
                      normalized_title(reference['title']) == normalized_title(paper['title'] or '') and
                      reference['year'] == paper['year'] and surnames(reference['authors']) == surnames(paper['authors']))
        if same_arxiv or same_doi or same_title:
            try:
                PdfFiles(fetcher.repository.root).locate(paper['id'])
                matches.append(paper)
            except PipelineError:
                pass
    if len(matches) == 1:
        paper = matches[0]
        return {'succeeded': True, 'already_present': True, 'metadata': paper, 'paper': paper,
                'error': None, 'initial_parse_status': None, 'parse_status': None,
                'reference_resolution': {'method': 'existing_verified_publication', 'paper_id': paper['id']}}
    if reference.get('arxiv_id'):
        result = fetch_arxiv_reference(fetcher, reference)
        if result['succeeded']:
            remember_resolution(fetcher, reference, result)
            return result
    if not reference.get('title') or not reference.get('authors') or not reference.get('year'):
        return fetch_arxiv_reference(fetcher, reference)
    result = sources.fetch(fetcher, reference, arxiv_title=lambda: fetch_arxiv_reference(fetcher, reference))
    remember_resolution(fetcher, reference, result)
    return result
