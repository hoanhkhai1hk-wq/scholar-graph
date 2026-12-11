"""Approved HTTP routes including QA SSE; no background job queue."""

import os
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Query, Response, Request, UploadFile, File
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, FileResponse
from starlette.exceptions import HTTPException
from starlette.concurrency import run_in_threadpool
from starlette.middleware.cors import CORSMiddleware

from .api_repository import ApiRepository
from .api_transport import paginate
from .api_uploads import UploadService
from .errors import PipelineError
from .validation import ContractGate
from .qa_routes import question_routes
from .graph_routes import graph_routes
from .retrieval import SearchService
from .retrieval_routes import retrieval_routes, SEARCH_HEADERS
from .vector_search import vector_from_environment
from .arxiv_fetch import ArxivFetcher
from .writing_routes import writing_routes
from .chart_routes import chart_routes
from .translation_routes import translation_routes
from .topology_routes import topology_routes
from .tracking import TrackingService
from .tracking_routes import tracking_routes
from .tracking_scheduler import ScheduleConfig, TrackingScheduler
from .pdf_files import PdfFiles
from .pdf_response import PdfResponse
from .workspace import Workspace
from .workspace_routes import workspace_routes
from .workspace_tasks import TaskRunner
from .workspace_task_routes import task_routes
from .parse_provenance import HEADER as PARSE_HEADER,response_header,latest as parse_metadata

PREFIX = "/api/v1"
LOCAL_ORIGINS = ["http://localhost:3000", "http://127.0.0.1:3000"]
ERROR_STATUS = {"PAPER_NOT_FOUND": 404, "UNSUPPORTED_FILE_TYPE": 415,
                "FILE_TOO_LARGE": 413, "VALIDATION_ERROR": 422,
                "PARSE_FAILED": 422, "OCR_FAILED": 422, "UPSTREAM_ERROR": 502,
                "CSV_INVALID": 422, "CHART_VALIDATION_FAILED": 422}


def create_app(*, data_dir=None, pipeline_factory=None):
    root = Path(data_dir or os.environ.get("SCHOLAR_GRAPH_DATA_DIR") or
                Path(__file__).resolve().parents[2] / "data" / "module-one").resolve()
    gate = ContractGate()
    repository = ApiRepository(root, gate)
    @asynccontextmanager
    async def lifespan(application):
        application.state.tracking_scheduler.start()
        application.state.workspace_tasks.start()
        try:
            yield
        finally:
            application.state.tracking_scheduler.stop()
            application.state.workspace_tasks.stop()

    app = FastAPI(title="ScholarGraph modules one, two, four, five and six", version="1.2.0", lifespan=lifespan)
    from .workspace_security import install_service_boundary
    install_service_boundary(app, root)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=LOCAL_ORIGINS,
        allow_methods=["GET", "POST", "PATCH", "DELETE"],
        allow_headers=["Content-Type", "Range", "If-Range"],
        expose_headers=["Location", "Link", *SEARCH_HEADERS, "X-ScholarGraph-Recommendation-Reason",
                        "X-ScholarGraph-Dedup-Warning", "X-ScholarGraph-Dedup-Warning-Encoding", "X-ScholarGraph-Dedup-Meta",
                        "X-ScholarGraph-QA-Meta", "X-ScholarGraph-Agent-Meta",
                        "Content-Disposition", "Accept-Ranges", "Content-Range", "ETag",PARSE_HEADER],
        allow_credentials=False,
    )
    app.state.repository = repository
    app.state.workspace = Workspace(repository)
    uploads = UploadService(root, gate, pipeline_factory)
    app.state.uploads = uploads
    app.state.workspace_tasks = TaskRunner(app.state.workspace)
    app.state.search = SearchService(repository, vector_from_environment(root))
    app.state.arxiv_fetcher = ArxivFetcher(repository, lock=uploads.lock)
    app.state.tracking = TrackingService(repository, app.state.arxiv_fetcher)
    from .workspace_tracking import WorkspaceTracking
    app.state.workspace_tracking = WorkspaceTracking(app.state.workspace, app.state.arxiv_fetcher)
    saved_schedule = app.state.workspace.read('settings', 'tracking')
    app.state.tracking_scheduler = TrackingScheduler(app.state.workspace_tracking, ScheduleConfig(**saved_schedule) if saved_schedule else ScheduleConfig.environment())

    def error_response(code, message, status):
        value = {"error_code": code, "message": message, "details": None}
        gate.error(value)
        return JSONResponse(value, status_code=status)

    @app.exception_handler(PipelineError)
    async def pipeline_error(request, error):
        gate.error(error.envelope())
        return JSONResponse(error.envelope(), status_code=ERROR_STATUS.get(error.code, 500))

    @app.exception_handler(RequestValidationError)
    async def invalid_request(request, error):
        return error_response("VALIDATION_ERROR", "请求参数不合法。", 422)

    @app.exception_handler(HTTPException)
    async def http_error(request, error):
        return error_response("PAPER_NOT_FOUND" if error.status_code == 404 else "VALIDATION_ERROR",
                              "无该资源或端点。" if error.status_code == 404 else "请求无法处理。",
                              error.status_code)

    @app.exception_handler(Exception)
    async def unexpected_error(request, error):
        response = error_response("INTERNAL_ERROR", "服务内部错误。", 500)
        # ServerErrorMiddleware sits outside user middleware. Preserve CORS on its fallback.
        origin = request.headers.get("origin")
        if origin in LOCAL_ORIGINS:
            response.headers["Access-Control-Allow-Origin"] = origin
            response.headers["Vary"] = "Origin"
        return response

    @app.get(PREFIX + "/papers")
    def papers(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1),
               title: str | None = None, year: int | None = None, source: str | None = None):
        return paginate(repository.papers(title=title, year=year, source=source), page, page_size)

    @app.post(PREFIX + "/papers", status_code=201)
    def upload(response: Response, file: UploadFile = File(...)):
        try:
            meta = uploads.single(file, response)
            response.headers["Location"] = f'{PREFIX}/papers/{meta["id"]}'
            return meta
        finally:
            file.file.close()

    @app.post(PREFIX + "/papers/batch", openapi_extra={"requestBody": {
        "required": True, "content": {"multipart/form-data": {"schema": {
            "type": "object", "properties": {"files": {"type": "array", "items": {
                "type": "string", "format": "binary"}}}, "required": ["files"]}}}}})
    async def batch(request: Request):
        # Awaited to completion: a worker thread prevents blocking status reads, not a job queue.
        try:
            form = await request.form(max_files=float("inf"), max_fields=float("inf"))
        except Exception:
            return {"succeeded": [], "failed": [{"filename": "(request)",
                    "error_code": "VALIDATION_ERROR", "error_message": "无法读取 multipart 文件列表。"}],
                    "succeeded_count": 0, "failed_count": 1}
        try:
            return await run_in_threadpool(uploads.batch, list(form.multi_items()))
        finally:
            await form.close()

    @app.get(PREFIX + "/papers/{paper_id}")
    def paper(paper_id: str, response: Response):
        value = repository.paper(paper_id)["paper_meta"]
        response_header(response,parse_metadata(root,paper_id))
        response.headers["Link"] = ", ".join(
            f'<{PREFIX}/papers/{paper_id}/{name}>; rel="{name}"'
            for name in ("chunks", "references", "citation-links", "file"))
        return value

    @app.get(PREFIX + "/papers/{paper_id}/parse-status")
    def status(paper_id: str,response: Response):
        value=repository.status(paper_id)
        response_header(response,parse_metadata(root,paper_id))
        return value

    @app.get(PREFIX + "/papers/{paper_id}/file", response_class=FileResponse)
    def original_pdf(paper_id: str):
        path = PdfFiles(root).locate(paper_id)
        return PdfResponse(path, media_type="application/pdf", filename="paper.pdf",
                            content_disposition_type="inline", headers={"X-Content-Type-Options": "nosniff"})

    @app.get(PREFIX + "/papers/{paper_id}/dedup-decision")
    def decision(paper_id: str):
        return repository.comparison(paper_id, kind="decision")

    @app.get(PREFIX + "/papers/{paper_id}/diff-summary")
    def diff(paper_id: str):
        return repository.comparison(paper_id, kind="diff")

    @app.get(PREFIX + "/papers/{paper_id}/chunks")
    def chunks(paper_id: str, page: int = Query(1, ge=1), page_size: int = Query(20, ge=1)):
        return repository.chunk_page(paper_id, page, page_size)

    @app.get(PREFIX + "/papers/{paper_id}/references")
    def references(paper_id: str, page: int = Query(1, ge=1), page_size: int = Query(20, ge=1)):
        return paginate(repository.paper(paper_id)["reference_entries"], page, page_size)

    @app.get(PREFIX + "/papers/{paper_id}/citation-links")
    def citations(paper_id: str, page: int = Query(1, ge=1), page_size: int = Query(20, ge=1),
                  ref_id: str | None = None, chunk_id: str | None = None):
        values = repository.paper(paper_id)["citation_links"]
        values = [item for item in values if (ref_id is None or item["ref_id"] == ref_id)
                  and (chunk_id is None or item["chunk_id"] == chunk_id)]
        return paginate(values, page, page_size)

    app.include_router(question_routes(repository))
    app.include_router(graph_routes(repository))
    app.include_router(retrieval_routes())
    app.include_router(writing_routes())
    app.include_router(chart_routes())
    app.include_router(translation_routes(repository))
    app.include_router(topology_routes(repository))
    app.include_router(tracking_routes())
    app.include_router(workspace_routes(app.state.workspace))
    app.include_router(task_routes(app.state.workspace, app.state.workspace_tasks, uploads))
    from .workspace_translation import translation_task_routes
    app.include_router(translation_task_routes(app.state.workspace, app.state.workspace_tasks))
    from .workspace_writing import writing_task_routes
    app.include_router(writing_task_routes(app.state.workspace, app.state.workspace_tasks))
    from .workspace_charts import chart_workspace_routes
    app.include_router(chart_workspace_routes())
    from .workspace_discovery import discovery_routes
    app.state.workspace_tasks.fetcher = app.state.arxiv_fetcher
    app.include_router(discovery_routes(app.state.workspace, app.state.workspace_tasks, app.state.workspace_tracking))
    from .workspace_structure import structure_routes
    app.include_router(structure_routes(app.state.workspace))
    from .workspace_recommendations import recommendation_routes
    app.include_router(recommendation_routes(app.state.workspace))
    from .workspace_layout import layout_routes
    app.include_router(layout_routes(app.state.workspace, app.state.workspace_tasks))
    from .workspace_formulas import formula_routes
    app.include_router(formula_routes(app.state.workspace, app.state.workspace_tasks))
    from .workspace_notes import note_routes
    app.include_router(note_routes(app.state.workspace))
    from .workspace_groups import group_routes
    app.include_router(group_routes(app.state.workspace))
    return app
