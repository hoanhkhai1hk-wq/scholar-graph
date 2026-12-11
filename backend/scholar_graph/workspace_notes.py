"""Additive evidence-note routes; existing answer and frozen-paper contracts stay intact."""
from typing import Annotated, Literal

from fastapi import APIRouter, Query, Response
from pydantic import BaseModel, ConfigDict, Field, StringConstraints

from .evidence_notes import EvidenceNotes
from .note_exports import export_notes

Identity = Annotated[str, StringConstraints(pattern=r'^[A-Za-z0-9][A-Za-z0-9._-]{0,255}$')]


class NoteCreate(BaseModel):
    model_config = ConfigDict(extra='forbid')
    paper_id: Identity
    chunk_id: Identity
    page_number: int = Field(ge=1, strict=True)
    quote: str | None = Field(default=None, min_length=1, max_length=20000)
    annotation: str = Field(default='', max_length=10000)
    group_id: Identity | None = None


class NoteEdit(BaseModel):
    model_config = ConfigDict(extra='forbid')
    annotation: str = Field(max_length=10000)
    expected_version: int = Field(ge=1, strict=True)


def note_routes(workspace):
    router = APIRouter(prefix='/api/v2/notes')
    notes = EvidenceNotes(workspace)

    @router.post('', status_code=201)
    def save(body: NoteCreate, response: Response):
        result = notes.save(body.paper_id, body.chunk_id, body.page_number, body.quote, body.annotation, body.group_id)
        response.status_code = 200 if result['already_saved'] else 201
        return result

    @router.get('')
    def listing(paper_id: Identity | None = None, order: Literal['newest', 'oldest', 'paper'] = 'newest',
                page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), group_id: Identity | None = None):
        return notes.listing(paper_id, order, page, page_size, scope(group_id))

    @router.get('/papers')
    def papers(group_id: Identity | None = None):
        return notes.papers(scope(group_id))

    @router.get('/export')
    def export(format: Literal['markdown', 'bibtex', 'ris'], paper_id: Identity | None = None,
               order: Literal['newest', 'oldest', 'paper'] = 'newest',
               origin: str | None = Query(None, max_length=2048), group_id: Identity | None = None):
        text = export_notes(notes.select(paper_id, order, note_ids=scope(group_id)), format, origin)
        mime, suffix = {'markdown': ('text/markdown', 'md'), 'bibtex': ('application/x-bibtex', 'bib'),
                        'ris': ('application/x-research-info-systems', 'ris')}[format]
        return Response(text, media_type=mime, headers={
            'Content-Disposition': f'attachment; filename="scholargraph-notes.{suffix}"',
            'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff'})

    @router.patch('/{note_id}')
    def edit(note_id: Identity, body: NoteEdit):
        return notes.edit(note_id, body.annotation, body.expected_version)

    def scope(identity):
        if identity is None:
            return None
        from .research_groups import ResearchGroups
        return ResearchGroups(workspace).note_ids(identity)

    return router
