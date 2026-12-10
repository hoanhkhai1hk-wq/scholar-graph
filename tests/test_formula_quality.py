"""Formula abstention, provenance and QA gates; no model quality claims from mocks."""
import copy
import asyncio
import json
from types import SimpleNamespace

from fastapi.testclient import TestClient
import pytest

from scholar_graph.api import create_app
from scholar_graph.errors import PipelineError
from scholar_graph.formula_quality import (
    REVIEW_VERSION, assess_formula, canonical_latex, filter_formula_evidence, suspected_formula)
from scholar_graph.grounded_model import GroundedModelAnswerer
from scholar_graph.qa import QuestionAnswerer
from scholar_graph.validation import ContractGate, chunk_anchor
from scholar_graph.workspace_formulas import formula_task
from scholar_graph.workspace_research import research_stream, validate_research
from test_validation_status import example_bundle


def passes(*values):
    return [{"view": view, "latex": value}
            for view, value in zip(("expanded", "tight", "review"), values)]


@pytest.mark.parametrize("left,right", [
    (r"\frac{QK^T}{\sqrt{d_k}}", r"\frac{Q K^{T}}{\sqrt{d_{k}}}"),
    (r"\mathrm{FFN}(x)=\max(0,x)", r"\operatorname{F F N}(x)=\operatorname*{m a x}(0,x)"),
    (r"\left(x_{i}\right)", r"(x_i)"),
    (r"\left\{x\right\}", r"\{x\}"),
])
def test_only_presentation_differences_are_ignored(left, right):
    assert canonical_latex(left) == canonical_latex(right)


@pytest.mark.parametrize("left,right", [
    ("x_1", "x_2"), ("x^T", "x_T"), ("x^{12}", "x^12"),
    (r"\frac{x}{y}", r"\frac{y}{x}"), ("x-y", "x+y"),
    ("d_k", "d"), ("xW_1+b_1", "xW_1+b_2"),
])
def test_math_differences_cannot_be_normalized_into_a_match(left, right):
    assert canonical_latex(left) != canonical_latex(right)


@pytest.mark.parametrize("value", [
    r"x}", r"\frac{x}{", "f(x", "x)", r"\frac{}{b}", r"\sqrt{}",
    r"\input{secret}", r"\invented{x}", r"\begin{aligned}x=1\end{equation}",
    r"\begin{aligned}x=1", "x+", r"\sqrt[3]{x}",
    r"\{x", "x_{}", "x^{}",
])
def test_malformed_or_unsupported_math_is_never_auto_adopted(value):
    try:
        canonical_latex(value)
    except (PipelineError, ValueError):
        pass
    else:
        pytest.fail("Malformed/unsupported formula was accepted")
    result = assess_formula(passes(value, value), "x=1")
    assert result["status"] == "unrecognized" and result["latex"] == ""


def test_matching_crops_are_checked_but_not_called_probability_or_semantic_proof():
    result = assess_formula(passes("x_1+y", r"x_{1}+y", "x_2+y"), "x1+y")
    assert result["status"] == "recognized_checked"
    assert result["validation"]["agreeing_views"] == 2
    assert result["confidence"]["probability"] is None
    assert not result["validation"]["mathematical_semantics_verified"]
    assert result["answer_eligible"] is False


def test_same_glyphs_cannot_prove_superscript_and_subscript_roles():
    # Native text extraction can lose 2-D roles; two identically wrong crops can
    # therefore pass these mechanical checks. They still may NOT enter an answer.
    result = assess_formula(passes("x_1^2", "x_1^2"), "x21")
    assert result["status"] == "recognized_checked"
    assert not result["validation"]["mathematical_semantics_verified"]
    assert not result["answer_eligible"]


@pytest.mark.parametrize("rows,source,reason", [
    (passes("x_1", "x_2", "x_3"), "x1", "INSUFFICIENT_VIEW_AGREEMENT"),
    (passes("x_1", "x_1"), "", "NO_NATIVE_SOURCE_GLYPHS"),
    (passes("x_1", "x_1"), "x2", "SOURCE_GLYPH_MISMATCH"),
    ([{"view": "expanded", "latex": "x"}] * 3, "x", "INSUFFICIENT_VIEW_AGREEMENT"),
    (None, None, "NO_NATIVE_SOURCE_GLYPHS"),
    (["bad"], "x", "INSUFFICIENT_VIEW_AGREEMENT"),
])
def test_disagreement_missing_source_or_duplicate_view_abstains(rows, source, reason):
    result = assess_formula(rows, source)
    assert result["status"] == "unrecognized" and result["latex"] == ""
    assert reason in result["validation"]["reasons"]


@pytest.mark.parametrize("text,kind", [
    (r"\frac{x}{y}", "text"), ("unknown characters", "formula"),
    ("Attention(Q,K,V) = softmax(QKT)", "text"), ("x_i = y^2", "text"),
    ("$x+y$", "text"), (r"\(x+y\)", "text"), ("y=x+1", "text"),
])
def test_suspected_math_is_detected_without_a_formula_chunk_label(text, kind):
    assert suspected_formula(text, kind)


@pytest.mark.parametrize("text", [
    "The model uses 6 encoder layers.", "Adam beta1=0.9 and beta2=0.98.",
    "The score is 28.4 BLEU.", "The authors use the Python function f(x).",
])
def test_ordinary_scientific_facts_remain_usable(text):
    assert not suspected_formula(text, "text")


def material(text=r"\frac{x}{y}", kind="formula"):
    bundle = example_bundle()
    bundle["chunks"][0].update(text=text, type=kind)
    bundle["reference_entries"], bundle["citation_links"] = [], []
    chunk = bundle["chunks"][0]
    row = {"evidence_id": "e1", "paper_id": chunk["paper_id"], "record_type": kind,
           "quote": text, "anchor": chunk_anchor(chunk)}
    return bundle, row


def test_low_formula_never_reaches_extractive_answer_or_source_anchors():
    bundle, row = material()
    answer, evidence = QuestionAnswerer(ContractGate()).answer(
        bundle, "这个公式是什么？", candidates=[row])
    assert answer["refused"] and not answer["anchors"] and evidence == []
    assert row["quote"] not in answer["answer"]


def test_formula_only_model_question_refuses_before_network_call():
    bundle, row = material()
    client = SimpleNamespace(complete=lambda *a, **k: pytest.fail("Unsafe formula reached model"))
    retriever = SimpleNamespace(retrieve=lambda *a: ([row], {}))
    answer, evidence = GroundedModelAnswerer(ContractGate(), client, retriever=retriever).answer(
        bundle, "这个公式是什么？")
    assert answer["refused"] and not evidence


def test_layout_formula_gates_unmarked_ocr_text_but_stale_layout_does_not():
    bundle, row = material("garbled OCR with no mathematical syntax", "text")
    chunk, meta = bundle["chunks"][0], bundle["paper_meta"]
    layout = {"paper_id": meta["id"], "file_hash": meta["file_hash"],
              "page_number": chunk["page_number"],
              "regions": [{"label": "formula", "bbox": chunk["bbox"]}]}
    assert filter_formula_evidence([bundle], [row], layout_pages=[layout])[0] == []
    stale = {**layout, "file_hash": "different"}
    assert filter_formula_evidence([bundle], [row], layout_pages=[stale])[0] == [row]


@pytest.mark.parametrize("generated", [r"\frac{x}{y}", "$x+y$", r"\(x+y\)", "y=x+1"])
def test_research_rejects_hallucinated_formula_even_when_plaintext_evidence_exists(generated):
    bundle, row = material("The attention mechanism combines query and key representations.", "text")
    proposal = {"refused": False, "paragraphs": [
        {"text": generated, "kind": "answer",
         "citations": [{"evidence_id": "e1", "quote": row["quote"]}]}], "calculations": []}
    with pytest.raises(PipelineError, match="凭空补写"):
        validate_research(proposal, [row], [bundle], ContractGate(), "公式是什么")


def test_streamed_research_marks_unrecognized_and_never_calls_model(monkeypatch):
    import scholar_graph.workspace_research as module
    bundle, _ = material("Attention(Q,K,V) = softmax(QKT)", "formula")
    pid = bundle["paper_meta"]["id"]
    workspace = SimpleNamespace(layout_pages=lambda _: [], paper=lambda _: {"author_profiles": []})
    repository = SimpleNamespace(paper=lambda _: bundle, gate=ContractGate())
    monkeypatch.setattr(module.DeepSeekClient, "environment",
                        lambda: pytest.fail("Unrecognized formula reached network"))
    async def collect():
        response = research_stream(workspace, repository, [pid], "Attention公式是什么？")
        return [frame async for frame in response.body_iterator]
    frames = asyncio.run(collect())
    final = next(json.loads(frame.split("\ndata: ",1)[1].strip())
                 for frame in frames if "\nevent: final\n" in frame)
    assert final["refused"]
    assert final["metadata"]["model_calls"] == []
    assert final["metadata"]["retrieval"]["formula_validation"]["blocked_count"] >= 1
    assert "未识别" in final["paragraphs"][0]["text"]


@pytest.mark.parametrize("proposal", [None, {}, {"refused": True, "paragraphs": None},
    {"refused": True, "paragraphs": [{"text": None, "kind": "limitation", "citations": []}]}])
def test_malformed_research_json_still_has_contract_error_not_type_error(proposal):
    with pytest.raises(PipelineError):
        validate_research(proposal, [], [], ContractGate(), "公式是什么")


def test_old_unchecked_formula_is_hidden_but_candidate_and_source_correction_survive(tmp_path):
    app = create_app(data_dir=tmp_path)
    bundle, _ = material()
    app.state.repository.store.paper(bundle)
    pid, w = bundle["paper_meta"]["id"], app.state.workspace
    row = {"paper_id": pid, "source_file_hash": bundle["paper_meta"]["file_hash"],
           "region_id": "p0001-r0000", "page_number": 1, "bbox": [.1,.2,.6,.3],
           "latex": "x_{wrong}", "status": "recognized_unreviewed", "notice": "old", "model": "PP-FormulaNet-S"}
    w.put("formula", pid + ":" + row["region_id"], row)
    client = TestClient(app)
    path = f"/api/v2/papers/{pid}/formulas"
    visible = client.get(path).json()["items"][0]
    assert visible["status"] == "unrecognized" and visible["latex"] == ""
    assert visible["recognized_latex"] == "x_{wrong}"
    assert w.read("formula", pid + ":" + row["region_id"])["latex"] == "x_{wrong}"
    assert client.patch(path + "/" + row["region_id"], json={
        "latex": "x_{correct}", "note": "Checked against original"}).status_code == 200
    corrected = client.get(path).json()["items"][0]
    assert corrected["status"] == "corrected_from_source"
    assert corrected["latex"] == "x_{correct}" and corrected["recognized_latex"] == "x_{wrong}"


def test_formula_task_persists_unrecognized_and_counts_every_region_once(tmp_path, monkeypatch):
    import scholar_graph.workspace_formulas as module
    app = create_app(data_dir=tmp_path)
    bundle, _ = material()
    app.state.repository.store.paper(bundle)
    pid, workspace = bundle["paper_meta"]["id"], app.state.workspace
    workspace.put("layout_page", pid + "-p0001", {
        "paper_id": pid, "file_hash": bundle["paper_meta"]["file_hash"], "page_number": 1,
        "regions": [{"label": "formula", "bbox": [.1,.2,.4,.3]},
                    {"label": "formula", "bbox": [.1,.4,.4,.5]}]})
    model = tmp_path / "model"; model.mkdir()
    (model / "inference.pdiparams").write_bytes(b"test weights; mocked protocol only")
    monkeypatch.setattr(module, "formula_model", lambda: model)
    monkeypatch.setattr(module.PdfFiles, "locate", lambda *a: tmp_path / "source.pdf")
    rows = [
        {"region_id": "p0001-r0000", "latex": "x_1", "passes": passes("x_1", "x_1"), "native_source_text": "x1"},
        {"region_id": "p0001-r0001", "latex": "y_1", "passes": passes("y_1", "y_2"), "native_source_text": "y1"}]
    monkeypatch.setattr(module.subprocess, "run", lambda *a, **k: SimpleNamespace(
        returncode=0, stdout=json.dumps(rows).encode()))
    progress = []
    runner = SimpleNamespace(cancelled=lambda _: False, update=lambda *a, **k: None,
                             progress=lambda identity,done,total,message: progress.append((done,total)))
    result = formula_task(workspace, "task", {"paper_id": pid}, runner)
    assert result["succeeded_count"] == 1 and result["unrecognized_count"] == 1
    assert result["failed_count"] == 1 and progress[-1] == (2,2)
    assert len(result["formulas"]) == 2
    assert result["formulas"][1]["latex"] == ""
    assert result["formulas"][1]["recognized_latex"] == "y_1"
    assert result["formulas"][1]["review_version"] == REVIEW_VERSION
    assert workspace.repository.paper(pid) == bundle
