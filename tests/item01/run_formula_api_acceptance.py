"""Real formula task/API in a private temp library; original parsed files stay read-only."""
import hashlib
from contextlib import closing
import json
import os
from pathlib import Path
import sqlite3
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "backend"))
from fastapi.testclient import TestClient
from scholar_graph.api import create_app
from scholar_graph.pdf_files import PdfFiles


def main():
    out = ROOT / "test-records/item01-formula-review-20261210"
    config = json.loads((out / "run-config.json").read_text(encoding="utf-8"))
    root = Path(tempfile.mkdtemp(prefix="scholar-graph-formula-api-"))
    original = ROOT / "data/item01-20261028/after/records"
    pid = "paper-" + "0a9bff1be3575cf9fe26a4a3d3a9175bc791ecec90de8b9deba4cff75d2b9476"
    files = {"paper_meta": "paper-meta.json", "chunks": "chunks.json",
             "reference_entries": "reference-entries.json", "citation_links": "citation-links.json"}
    bundle = {key: json.loads((original / "papers" / pid / filename).read_text(encoding="utf-8"))
              for key, filename in files.items()}
    database = original / "workspace.sqlite3"
    journal = original / "workspace.sqlite3-wal"
    if journal.exists() and journal.stat().st_size:
        raise RuntimeError("Historical layout DB has an active WAL; refusing an inconsistent immutable read")
    # mode=ro alone can create WAL/SHM sidecars. This historical DB is static;
    # immutable read plus explicit close leaves its folder byte-for-byte intact.
    with closing(sqlite3.connect(database.as_uri() + "?mode=ro&immutable=1", uri=True)) as db:
        layouts = [json.loads(row[0]) for row in db.execute(
            "SELECT value FROM records WHERE kind='layout_page' AND id LIKE ? ORDER BY id",
            (pid + "-p%",))]
    assert len(layouts) == 15
    for region in config["regions"]:
        page = next(p for p in layouts if p["page_number"] == region["page_number"])
        index = int(region["region_id"].split("-r")[1])
        assert page["regions"][index]["label"] == "formula"
        assert page["regions"][index]["bbox"] == region["bbox"]
    for key in list(os.environ):
        if any(s in key.upper() for s in ("API_KEY", "TOKEN", "SECRET", "PASSWORD")):
            os.environ.pop(key)
    os.environ.update(SCHOLAR_GRAPH_TRACKING_ENABLED="false", SCHOLAR_GRAPH_QA_MODE="extractive",
                      SCHOLAR_GRAPH_FORMULA_MODEL_DIR=config["model_dir"],
                      PADDLE_PDX_CACHE_HOME=str(root / "cache"),
                      PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK="True", PYTHONIOENCODING="utf-8")
    app = create_app(data_dir=root / "records")
    app.state.repository.store.paper(bundle)
    PdfFiles(app.state.repository.root).retain(config["source"], bundle["paper_meta"])
    for layout in layouts:
        app.state.workspace.put("layout_page", f'{pid}-p{layout["page_number"]:04d}', layout)
    def frozen():
        return {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                for p in (app.state.repository.root / "papers" / pid).glob("*.json")}
    before = frozen()
    started = time.perf_counter()
    with TestClient(app) as client:
        response = client.post(f"/api/v2/papers/{pid}/formula-tasks")
        response.raise_for_status()
        task = response.json()
        print("actual local formula task:", task["id"], flush=True)
        while task["status"] in ("queued", "running", "cancelling"):
            if time.perf_counter() - started > 300:
                raise TimeoutError("Actual formula task exceeded 300s")
            time.sleep(.25)
            response = client.get("/api/v2/tasks/" + task["id"])
            response.raise_for_status()
            task = response.json()
        (out / "api-task.json").write_text(json.dumps(task, ensure_ascii=False, indent=2), encoding="utf-8")
        formulas = client.get(f"/api/v2/papers/{pid}/formulas")
        formulas.raise_for_status()
        visible = formulas.json()
        (out / "api-formulas.json").write_text(json.dumps(visible, ensure_ascii=False, indent=2), encoding="utf-8")
    rows = visible["items"]
    checked = [r for r in rows if r["status"] == "recognized_checked"]
    unknown = [r for r in rows if r["status"] == "unrecognized"]
    assert len(rows) == 6 and len(checked) == 4 and len(unknown) == 2
    assert all(not r["latex"] and r["recognized_latex"] for r in unknown)
    assert all(r["answer_eligible"] is False and r["confidence"]["probability"] is None for r in rows)
    assert app.state.workspace.all("formula_correction") == []
    assert task["status"] == "partial" and task["result"]["succeeded_count"] == 4
    assert task["result"]["failed_count"] == 2 and task["result"]["unrecognized_count"] == 2
    assert frozen() == before
    report = {
        "scope": "actual FastAPI task, real local PP-FormulaNet-S, cached real layout; no re-parse/re-layout claim",
        "runtime_root": str(root), "task_id": task["id"], "task_status": task["status"],
        "regions": 6, "checked": 4, "unrecognized": 2,
        "source_corrections": 0, "model_api_calls": 0, "frozen_json_unchanged": True,
        "elapsed_seconds": round(time.perf_counter()-started,3),
        "source_pdf_sha256": hashlib.sha256(Path(config["source"]).read_bytes()).hexdigest(),
        "frozen_sha256": before,
    }
    (out / "api-acceptance.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
