"""Reproduce the six existing source-reviewed formulas without rewriting a library.

Gold transcriptions are loaded only by this evaluator, never by the recognizer.
Use --run-inference for fresh before/after local-model runs. The default scores
the recorded real outputs and fails if a source, case or provenance is missing.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "backend"))
from scholar_graph.errors import PipelineError
from scholar_graph.formula_quality import assess_formula, canonical_latex, checked_latex

BASELINE_COMMIT = "135e024665b73326dccad556914722fb044606d4"
SOURCE_HASH = "0a9bff1be3575cf9fe26a4a3d3a9175bc791ecec90de8b9deba4cff75d2b9476"


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def same_expression(candidate, expected):
    try:
        return canonical_latex(candidate) == canonical_latex(expected)
    except (PipelineError, ValueError, TypeError):
        return False


def metrics(rows):
    total = len(rows)
    adopted = [row for row in rows if row["adopted"]]
    correct = sum(row["correct"] for row in adopted)
    return {
        "total": total, "adopted": len(adopted), "correct_adopted": correct,
        "incorrect_adopted": len(adopted) - correct, "unrecognized": total - len(adopted),
        "adopted_precision": correct / len(adopted) if adopted else None,
        "coverage": len(adopted) / total if total else None,
        "end_to_end_correct_fraction": correct / total if total else None,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--evidence-dir", type=Path, default=ROOT / "test-records/item01-formula-review-20261210")
    parser.add_argument("--run-inference", action="store_true")
    args = parser.parse_args()
    out = args.evidence_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    config = json.loads((out / "run-config.json").read_text(encoding="utf-8"))
    source, model = Path(config["source"]), Path(config["model_dir"])
    assert digest(source) == SOURCE_HASH, "Wrong source PDF; do not substitute a later edition"
    fixture = ROOT / "tests/item01/check_formulas.py"
    expected = runpy.run_path(str(fixture), run_name="formula_evaluation_fixture")["EXPECTED"]
    durations = {}
    if args.run_inference:
        runtime = Path(tempfile.mkdtemp(prefix="scholar-graph-formula-eval-"))
        manifest = runtime / "regions.json"
        manifest.write_text(json.dumps(config["regions"]), encoding="utf-8")
        baseline_worker = runtime / "baseline_worker.py"
        baseline_worker.write_bytes(subprocess.check_output([
            "git", "show", BASELINE_COMMIT + ":backend/scholar_graph/_formula_worker.py"], cwd=ROOT))
        env = {k: v for k, v in os.environ.items()
               if not any(s in k.upper() for s in ("API_KEY", "TOKEN", "SECRET", "PASSWORD"))}
        env.update(PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK="True", PYTHONIOENCODING="utf-8",
                   PADDLE_PDX_CACHE_HOME=str(runtime / "cache"), OMP_NUM_THREADS="4")
        for name, worker in [("baseline", baseline_worker),
                             ("review", ROOT / "backend/scholar_graph/_formula_worker.py")]:
            started = time.perf_counter()
            result = subprocess.run([sys.executable, str(worker), str(source), str(manifest), str(model)],
                                    cwd=runtime, env=env, capture_output=True, timeout=300)
            (out / (name + "-worker.log")).write_bytes(result.stderr)
            (out / (name + "-predictions.json")).write_bytes(result.stdout)
            durations[name] = round(time.perf_counter() - started, 3)
            if result.returncode:
                raise RuntimeError(name + " actual formula inference failed; inspect retained log")
        (out / "inference-durations.json").write_text(json.dumps(durations, indent=2), encoding="utf-8")
    baseline = json.loads((out / "baseline-predictions.json").read_bytes())
    reviewed = json.loads((out / "review-predictions.json").read_bytes())
    assert len(baseline) == len(reviewed) == len(expected) == 6
    before, after = {r["region_id"]: r for r in baseline}, {r["region_id"]: r for r in reviewed}
    assert set(before) == set(after) == set(expected)
    cases, before_rows, after_rows = [], [], []
    for region_id, (page, gold, note) in expected.items():
        raw = before[region_id]["latex"]
        try:
            checked_latex(raw)  # Exact old task's length/brace/unsafe-command gate.
            old_adopted = True
        except PipelineError:
            old_adopted = False
        assessment = assess_formula(after[region_id]["passes"], after[region_id]["native_source_text"],
                                    after[region_id].get("native_subscripts"))
        old_correct = same_expression(raw, gold)
        new_correct = same_expression(assessment["latex"], gold) if assessment["latex"] else False
        before_rows.append({"adopted": old_adopted, "correct": old_correct})
        after_rows.append({"adopted": assessment["status"] == "recognized_checked", "correct": new_correct})
        cases.append({
            "region_id": region_id, "page_number": page, "source_reviewed_expected_latex": gold,
            "source_review_note": note, "baseline_latex": raw, "baseline_adopted": old_adopted,
            "baseline_correct": old_correct, "review_passes": after[region_id]["passes"],
            "native_source_text": after[region_id]["native_source_text"],
            "review_result": assessment, "review_adopted_correct": new_correct,
        })
    report = {
        "dataset": "existing six display regions, official Attention v1, pages 3/4/5/7",
        "gold_origin": "existing Codex source-image transcriptions; not independent human or held-out evaluation",
        "equality": "presentation-normalized expression equality, script binding/operator preserved; not algebraic equivalence",
        "baseline_commit": BASELINE_COMMIT, "source_sha256": SOURCE_HASH,
        "model": "PP-FormulaNet-S", "model_sha256": digest(model / "inference.pdiparams"),
        "fixture_sha256": digest(fixture),
        "before": metrics(before_rows), "after": metrics(after_rows),
        "raw_candidate_correct_before": sum(r["baseline_correct"] for r in cases),
        "formula_answers_automatically_published": 0,
        "limitations": [
            "Only six detected display regions; no full-paper/inline/scanned-formula accuracy claim.",
            "Missing or unsupported formulas count as unrecognized in the six-case denominator.",
            "Same-model multi-crop agreement can repeat an error; native glyph bags do not verify 2-D script roles.",
            "No calibrated probability is available. All automatic formulas remain ineligible for QA evidence.",
            "The recognizer was not retrained. New runs can use native glyph positions for a single subscript correction. Historical recordings without positions retain the previous checks.",
        ],
        "cases": cases,
    }
    for name in ("baseline-predictions.json", "review-predictions.json", "baseline-worker.log", "review-worker.log"):
        report.setdefault("evidence_sha256", {})[name] = digest(out / name)
    (out / "accuracy-comparison.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("before", "after")}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
