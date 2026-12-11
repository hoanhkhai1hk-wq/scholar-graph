from fastapi import APIRouter, Query
from pydantic import BaseModel, ConfigDict, Field, StringConstraints
from typing import Annotated

from .comparison_matrix import build_matrix
from .research_groups import ResearchGroups
from .workspace_notes import Identity


class GroupCreate(BaseModel):
    model_config = ConfigDict(extra='forbid')
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=120)]
    description: str = Field(default='', max_length=2000)
    paper_ids: list[Identity] = Field(default_factory=list, max_length=10)


class GroupEdit(GroupCreate):
    expected_version: int = Field(ge=1, strict=True)


class GroupQuestion(BaseModel):
    model_config = ConfigDict(extra='forbid')
    text: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)]
    expected_paper_ids: list[Identity] | None = Field(default=None, max_length=10)


def group_routes(workspace):
    router = APIRouter(prefix='/api/v2/groups')
    groups = ResearchGroups(workspace)

    @router.get('')
    def listing():
        return groups.listing()

    @router.post('', status_code=201)
    def create(body: GroupCreate):
        return groups.create(body.name, body.description, body.paper_ids)

    @router.get('/{group_id}')
    def detail(group_id: Identity):
        return groups.get(group_id)

    @router.patch('/{group_id}')
    def edit(group_id: Identity, body: GroupEdit):
        return groups.update(group_id, body.name, body.description, body.paper_ids, body.expected_version)

    @router.post('/{group_id}/session')
    def session(group_id: Identity):
        return groups.open_session(group_id)

    @router.post('/{group_id}/questions', status_code=201)
    def question(group_id: Identity, body: GroupQuestion):
        return groups.question(group_id, body.text, body.expected_paper_ids)

    @router.get('/{group_id}/questions')
    def questions(group_id: Identity, page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100)):
        return groups.questions(group_id, page, page_size)

    @router.post('/{group_id}/notes/{note_id}')
    def attach(group_id: Identity, note_id: Identity):
        return groups.attach(group_id, note_id)

    @router.delete('/{group_id}/notes/{note_id}')
    def unlink(group_id: Identity, note_id: Identity):
        return groups.unlink(group_id, note_id)

    @router.get('/{group_id}/matrix')
    def matrix(group_id: Identity):
        return build_matrix(workspace, groups.get(group_id))

    return router
