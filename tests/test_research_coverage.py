"""Offline checks of v2 research streams. Model outputs are deterministic fixtures."""
import asyncio
import json
from types import SimpleNamespace

import pytest

from scholar_graph import workspace_research as research
from scholar_graph.errors import PipelineError
from scholar_graph.validation import ContractGate, chunk_anchor
from scholar_graph.workspace_overview import is_overview_question
from test_validation_status import example_bundle


def paper(pid, text):
    bundle = example_bundle()
    bundle["paper_meta"].update(id=pid, title="Study " + pid)
    bundle["chunks"][0].update(paper_id=pid, chunk_id=pid + "-chunk", text=text,
                                section_path=["Abstract"], type="text")
    bundle.update(reference_entries=[], citation_links=[])
    return bundle


def paragraph(index, text, **extra):
    return {"text": text, "kind": "answer", "citations": [{"evidence_id": f"e{index}", **extra}]}


def test_numbers_cannot_be_borrowed_across_papers():
    bundles = [paper("a", "The score was 18 points."), paper("b", "The score was 25 points.")]
    evidence = [{"evidence_id": f"e{i}", "anchor": chunk_anchor(b["chunks"][0]),
                 "quote": b["chunks"][0]["text"]} for i, b in enumerate(bundles, 1)]
    doc = {"refused": False, "paragraphs": [paragraph(1, "得分为25。"), paragraph(2, "得分为25。")]}
    with pytest.raises(PipelineError, match="数值"):
        research.validate_research(doc, evidence, bundles, ContractGate(), "得分？", allow_source_ids=True)
    doc["paragraphs"][0]["text"] = "得分为18。"
    assert not research.validate_research(doc, evidence, bundles, ContractGate(), "得分？", allow_source_ids=True)["refused"]


@pytest.mark.parametrize("question", ["这几篇论文各自研究什么？", "这两篇文章分别讲了什么？"])
def test_group_overview_intent(question):
    assert is_overview_question(question)
    assert not is_overview_question("这几篇论文各自研究了多少人？")


def run_stream(monkeypatch, question, *, incomplete=False, rewrite_failure=False):
    papers = {"a": paper("a", "本研究讨论光谱校准与仪器漂移对测量结果的影响以及应对方法。"),
              "b": paper("b", "Spectral calibration reduces sensor drift under varying temperatures.")}
    repo = SimpleNamespace(paper=papers.__getitem__, gate=ContractGate())
    workspace = SimpleNamespace(read=lambda *_: {}, paper=lambda _: {"author_profiles": []})
    phases = []

    def complete(messages, *, phase, **kwargs):
        phases.append(phase)
        if phase == "workspace_query_rewrite":
            if rewrite_failure:
                raise PipelineError("UPSTREAM_ERROR", "检索词转换超时")
            return {"content": json.dumps({"queries": ["spectral calibration"]})}
        evidence = json.loads(messages[1]["content"])["evidence"]
        rows = [paragraph(i, "研究光谱校准。", quote=row["quote"]) for i, row in enumerate(evidence, 1)]
        if incomplete:
            rows = [paragraph(1, "所有文献都支持同一结论。")]
        return {"content": json.dumps({"refused": False, "paragraphs": rows})}

    client = SimpleNamespace(stream_complete=complete, calls=[], cancel=lambda: None, timeout=60)
    monkeypatch.setattr(research.DeepSeekClient, "environment", lambda: client)
    for key, val in {"SCHOLAR_GRAPH_QA_MODE": "deepseek", "SCHOLAR_GRAPH_WORKSPACE_RETRIEVAL": "lexical",
                     "DEEPSEEK_MODEL": "fixture", "DEEPSEEK_API_KEY": "fixture"}.items():
        monkeypatch.setenv(key, val)

    async def collect():
        response = research.research_stream(workspace, repo, list(papers), question)
        return [block async for block in response.body_iterator]

    frames = asyncio.run(collect())
    final = [json.loads(s.split("\ndata: ", 1)[1]) for s in frames if "\nevent: final\n" in s]
    assert len(final) == 1, frames
    return final[0], phases


def test_chinese_hit_does_not_block_english_paper_retrieval(monkeypatch):
    result, phases = run_stream(monkeypatch, "光谱校准")
    retrieval = result["metadata"]["retrieval"]
    assert phases == ["workspace_query_rewrite", "workspace_research_1"]
    assert retrieval["query_rewrite"]["target_paper_ids"] == ["b"]
    assert retrieval["paper_evidence_counts"] == {"a": 1, "b": 1}
    assert [p["citations"][0]["anchor"]["paper_id"] for p in result["paragraphs"]] == ["a", "b"]


def test_supplement_error_preserves_found_sources(monkeypatch):
    result, _ = run_stream(monkeypatch, "光谱校准", rewrite_failure=True)
    retrieval = result["metadata"]["retrieval"]
    assert retrieval["query_rewrite"]["status"] == "discarded"
    assert retrieval["paper_evidence_counts"] == {"a": 1, "b": 0}
    assert not result["refused"]


def test_preset_only_uses_real_passages(monkeypatch):
    result, phases = run_stream(monkeypatch, "这几篇论文各自研究什么？")
    assert phases == ["workspace_research_1"]
    assert result["metadata"]["retrieval"]["paper_titles"] == {"a": "Study a", "b": "Study b"}
    assert len(result["paragraphs"]) == 2 and not result["refused"]


def test_incomplete_comparison_keeps_source_not_generalization(monkeypatch):
    result, _ = run_stream(monkeypatch, "这几篇论文有哪些共同点和区别？", incomplete=True)
    assert result["refused"]
    assert "所有文献" not in result["paragraphs"][0]["text"]
    assert result["paragraphs"][0]["citations"][0]["anchor"]["paper_id"] == "a"


@pytest.mark.parametrize("question,count,expected", [
    ("第一篇论文里光谱校准与漂移的关系是什么？", 2, False),
    ("这篇论文主要讲什么？", 2, False),
    ("这两篇论文有什么区别？", 2, True),
    ("这两篇论文有什么区别？", 3, False),
    ("它们有什么联系？", 3, True),
    ("这几篇论文各自研究什么？", 10, True),
])
def test_only_an_explicit_group_request_requires_all_sources(question, count, expected):
    relation = research.is_relation_question(question, count)
    assert research.requires_full_coverage(question, count, relation) is expected
