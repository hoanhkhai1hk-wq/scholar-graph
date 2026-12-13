"use client";

import { useEffect, useRef, useState } from "react";
import type { Paged, PaperMeta } from "@/lib/types";
import { workspaceRequest, type PaperView } from "@/lib/workspace";

const pageSize = 100;
const scopeKey = "sg.research.scope";
const title = (p: PaperMeta) => p.title || p.arxiv_id || p.id;

type Props = {
  initial: PaperMeta[];
  initialTotal: number;
  selected: string[];
  onChange: (ids: string[]) => void;
  running: boolean;
};

function savedIds() {
  const paper = new URLSearchParams(window.location.search).get("paper");
  if (paper) return [paper];
  try {
    const ids: unknown = JSON.parse(localStorage.getItem(scopeKey) ?? "[]");
    if (Array.isArray(ids)) return [...new Set(ids.filter((id): id is string =>
      typeof id === "string" && id.length > 0))].slice(0, 10);
  } catch { /* Storage may be disabled. */ }
  return [];
}

export default function ResearchPaperPicker({ initial, initialTotal, selected, onChange, running }: Props) {
  const [filter, setFilter] = useState("");
  const [page, setPage] = useState(1);
  const [result, setResult] = useState({ rows: initial, total: initialTotal });
  const [busy, setBusy] = useState(false);
  const [failed, setFailed] = useState(false);
  const [attempt, setAttempt] = useState(0);
  const [ready, setReady] = useState(false);
  const [missing, setMissing] = useState(false);
  const [labels, setLabels] = useState(new Map<string, string>());
  const startingIds = useRef(selected);
  const query = filter.trim();

  useEffect(() => {
    const controller = new AbortController();
    const ids = startingIds.current.length ? startingIds.current : savedIds();
    async function resolve(id: string) {
      const local = initial.find(p => p.id === id);
      if (local) return local;
      if (id === "." || id === "..") return null;
      try {
        const view = await workspaceRequest<PaperView>("/papers/" + encodeURIComponent(id), { signal: controller.signal });
        if (!view.archived && !view.hidden_version && view.paper.id === id) return view.paper;
      } catch { /* Show an explicit warning below. */ }
      return null;
    }
    void Promise.all(ids.map(resolve)).then(rows => {
      if (controller.signal.aborted) return;
      const valid = rows.filter((p): p is PaperMeta => p !== null);
      setLabels(new Map(valid.map(p => [p.id, title(p)])));
      setMissing(valid.length !== ids.length);
      onChange(valid.map(p => p.id));
      setReady(true);
    });
    return () => controller.abort();
  }, [initial, onChange]);

  useEffect(() => {
    if (ready && !missing) {
      try { localStorage.setItem(scopeKey, JSON.stringify(selected)); } catch { /* Session only. */ }
    }
  }, [ready, selected, missing]);

  useEffect(() => {
    setFailed(false);
    if (page === 1 && !query) {
      setBusy(false);
      setResult({ rows: initial, total: initialTotal });
      return;
    }
    setBusy(true);
    const controller = new AbortController();
    const params = new URLSearchParams({ page: String(page), page_size: String(pageSize), title: query });
    const timer = window.setTimeout(async () => {
      try {
        const data = await workspaceRequest<Paged<PaperView>>("/papers?" + params, { signal: controller.signal });
        if (controller.signal.aborted) return;
        if (page > Math.max(1, data.total_pages)) setPage(Math.max(1, data.total_pages));
        else setResult({ rows: data.items.map(item => item.paper), total: data.total });
      } catch {
        if (!controller.signal.aborted) setFailed(true);
      } finally {
        if (!controller.signal.aborted) setBusy(false);
      }
    }, query ? 220 : 0);
    return () => { window.clearTimeout(timer); controller.abort(); };
  }, [query, page, attempt, initial, initialTotal]);

  function toggle(id: string, name?: string) {
    const next = new Map(labels);
    if (selected.includes(id)) next.delete(id);
    else if (name && selected.length < 10) next.set(id, name);
    setMissing(false);
    setLabels(next);
    onChange([...next.keys()]);
  }

  const pages = Math.max(1, Math.ceil(result.total / pageSize));
  return <div className="sg-chat__papers">
    <label className="sg-field">本次研究的论文（已选 {selected.length}，最多 10 篇）
      <input className="sg-input" placeholder="搜索论文标题" value={filter}
        onChange={e => { setFilter(e.target.value); setPage(1); }} />
    </label>
    {!ready && <p role="status">正在恢复已选论文…</p>}
    {missing && <p role="alert">部分论文无法读取或已归档，请核对选择。刷新可重试。</p>}
    {selected.length > 0 && <div className="sg-chat__selection" aria-label="已选论文">
      {selected.map(id => <button type="button" key={id} className="sg-btn sg-btn--ghost" disabled={running || !ready}
        title={labels.get(id) || id}
        aria-label={"移除 " + (labels.get(id) || id)} onClick={() => toggle(id)}><span>{labels.get(id) || id}</span> ×</button>)}
    </div>}
    {busy ? <p role="status">正在查找论文…</p> : failed ?
      <p role="alert">论文列表加载失败。<button type="button" onClick={() => setAttempt(n => n + 1)}>重试</button></p> :
      <>
        <div className="sg-chat__paper-list">
          {result.rows.map(p => <label className="sg-chat__paper" key={p.id}>
            <input type="checkbox" checked={selected.includes(p.id)}
              disabled={!ready || running || (!selected.includes(p.id) && selected.length >= 10)}
              onChange={() => toggle(p.id, title(p))} /><span>{title(p)}</span>
          </label>)}
        </div>
        {!result.rows.length && <p>{query ? "没有匹配的论文。" : "论文库为空，请先上传论文。"}</p>}
        {pages > 1 && <nav className="sg-chat__pagination" aria-label="论文翻页">
          <button type="button" className="sg-btn sg-btn--ghost" disabled={page <= 1} onClick={() => setPage(page - 1)}>上一页</button>
          <span aria-live="polite">第 {page} / {pages} 页，共 {result.total} 篇</span>
          <button type="button" className="sg-btn sg-btn--ghost" disabled={page >= pages} onClick={() => setPage(page + 1)}>下一页</button>
        </nav>}
      </>}
  </div>;
}
