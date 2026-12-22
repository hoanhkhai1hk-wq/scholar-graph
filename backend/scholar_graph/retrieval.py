"""Rank real published Chunks; transport wrappers never alter frozen records."""

from collections import Counter
import math

from .errors import PipelineError
from .qa_evidence import terms, numbers
from .validation import chunk_anchor
from .evidence_location import evidence_location
from .rank_fusion import contribution_fusion


def load_bundles(repository, paper_ids=None):
    ids = paper_ids if paper_ids is not None else [paper["id"] for paper in repository.papers()]
    if len(ids) != len(set(ids)):
        raise PipelineError("VALIDATION_ERROR", "论文集合不接受重复 id。")
    return [repository.paper(pid) for pid in ids]


def lexical_ranking(chunks, question):
    def tokens(text):
        return terms(text) | {"number:" + value for value in numbers(text)}
    query = tokens(question)
    documents = [tokens(chunk["text"]) for chunk in chunks]
    if not chunks or not query:
        return []
    # Each document is a set. Count each word once per document in one pass.
    frequencies = Counter(word for doc in documents for word in doc)
    idf = {word: 1 + math.log((len(chunks) + 1) / (1 + frequencies[word]))
           for word in frequencies.keys() | query}
    qnorm = math.sqrt(sum(idf[word] ** 2 for word in query))
    result = []
    for chunk, document in zip(chunks, documents, strict=True):
        overlap = query & document
        if overlap:
            dnorm = math.sqrt(sum(idf[word] ** 2 for word in document))
            score = sum(idf[word] ** 2 for word in overlap) / (qnorm * dnorm)
            result.append((chunk["chunk_id"], min(1.0, score)))
    return sorted(result, key=lambda item: (-item[1], item[0]))


def fuse_ranks(dense, sparse, k=60, *, explain=False):
    """Fuse actual dense/sparse recall; nonpositive sparse matches contribute nothing."""
    dense_order = sorted(dense, key=lambda cid: (-dense[cid], cid))
    sparse_order = sorted((cid for cid in sparse if sparse[cid] > 0), key=lambda cid: (-sparse[cid], cid))
    ranked, trace = contribution_fusion({"dense": dense_order, "sparse": sparse_order}, k=k)
    return (ranked, trace) if explain else ranked


class SearchService:
    def __init__(self, repository, vector=None):
        self.repository, self.vector = repository, vector

    def search(self, question, paper_ids=None, minimum=0):
        bundles = load_bundles(self.repository, paper_ids)
        chunks = [chunk for bundle in bundles for chunk in bundle["chunks"]]
        by_id = {chunk["chunk_id"]: chunk for chunk in chunks}
        if len(by_id) != len(chunks):
            raise PipelineError("VALIDATION_ERROR", "检索集合 Chunk id 必须全局唯一。")
        method, vector_status = "lexical", "NOT_ENABLED"
        if self.vector and chunks:
            try:
                ranked = self.vector.search(chunks, question)
                method, vector_status = "bge_m3_hybrid", "READY"
            except VectorUnavailable:
                ranked = lexical_ranking(chunks, question)
                vector_status = "UNAVAILABLE"
        else:
            ranked = lexical_ranking(chunks, question)
        items, seen = [], set()
        for cid, score in ranked:
            if cid not in by_id or cid in seen or not math.isfinite(score) or not 0 <= score <= 1:
                raise PipelineError("VALIDATION_ERROR", "检索结果包含错误索引或非法相关度。")
            seen.add(cid)
            if score < minimum or score <= 0:
                continue
            chunk = by_id[cid]
            anchor = chunk_anchor(chunk)
            self.repository.gate.record("Chunk", chunk)
            self.repository.gate.anchor(anchor, bundles)
            item = {"chunk": chunk, "anchor": anchor, "relevance": score, "retrieval_method": method,
                    "location": evidence_location(chunk)}
            fusion = getattr(self.vector, "last_evidence", None) if method == "bge_m3_hybrid" else None
            if isinstance(fusion, dict) and "fusion" in fusion:
                trace = fusion["fusion"]
                item["fusion"] = {"method": trace["method"], "k": trace["k"],
                                  "routes": trace["routes"], **trace["hits"][cid]}
            items.append(item)
        reason = "OK" if items else "EMPTY_CORPUS" if not chunks else "NO_MATCHING_CHUNKS"
        return items, {"method": method, "vector_status": vector_status, "reason": reason}


class VectorUnavailable(Exception):
    """Dependency/model/worker unavailable: explicit lexical fallback, never fake vectors."""
