"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import type { Paged } from "@/lib/types";
import { workspacePost, workspaceRequest } from "@/lib/workspace";
import { downloadNotes, notesChanged, type EvidenceNote, type NotedPaper } from "@/lib/evidence-notes";
import AnchorTag from "./AnchorTag";

export default function EvidenceNotesPanel({ paperId, groupId }: { paperId: string; groupId?: string }) {
  const [scope, setScope] = useState(paperId), [order, setOrder] = useState("newest"), [page, setPage] = useState(1);
  const [papers, setPapers] = useState<NotedPaper[]>([]), [data, setData] = useState<Paged<EvidenceNote> | null>(null);
  const [loading, setLoading] = useState(true), [error, setError] = useState(""), [notice, setNotice] = useState("");
  const [editing, setEditing] = useState<EvidenceNote | null>(null), [draft, setDraft] = useState(""), [busy, setBusy] = useState(false);
  const [format, setFormat] = useState<"markdown" | "bibtex" | "ris">("markdown");
  const generation = useRef(0);
  const load = useCallback(async () => {
    const current = ++generation.current; setLoading(true);
    try {
      const query = new URLSearchParams({ order, page: String(page), page_size: "10" });
      if (scope) query.set("paper_id", scope);
      if (groupId) query.set("group_id", groupId);
      const [value, registry] = await Promise.all([
        workspaceRequest<Paged<EvidenceNote>>(`/notes?${query}`), workspaceRequest<{ items: NotedPaper[] }>(`/notes/papers${groupId ? `?group_id=${encodeURIComponent(groupId)}` : ""}`),
      ]);
      if (generation.current === current) { setData(value); setPapers(registry.items); setError(""); }
    } catch (cause) { if (generation.current === current) setError(cause instanceof Error ? cause.message : "笔记读取失败，请重试。"); }
    finally { if (generation.current === current) setLoading(false); }
  }, [scope, order, page, groupId]);
  useEffect(() => { void load(); const refresh = () => void load(); window.addEventListener("sg:notes-changed", refresh); return () => { generation.current++; window.removeEventListener("sg:notes-changed", refresh); }; }, [load]);
  return <section className="sg-evidence-notes" aria-label="证据笔记列表">
    <h2 className="sg-sr-only">证据笔记</h2><p className="sg-help">原文依据与个人判断分开保存。</p>
    <div className="sg-notes-filters"><label className="sg-field">论文<select className="sg-input" aria-label="笔记论文筛选" value={scope} disabled={!!editing} onChange={e => { setScope(e.target.value); setPage(1); }}><option value="">全部论文</option>{paperId ? <option value={paperId}>当前论文</option> : null}{papers.filter(p => p.paper_id !== paperId).map(p => <option key={p.paper_id} value={p.paper_id}>{p.title || p.paper_id}（{p.count}）</option>)}</select></label>
      <label className="sg-field">排序<select className="sg-input" aria-label="笔记排序" value={order} disabled={!!editing} onChange={e => { setOrder(e.target.value); setPage(1); }}><option value="newest">收藏时间 · 最新在前</option><option value="oldest">收藏时间 · 最早在前</option><option value="paper">按论文标题</option></select></label></div>
    <div className="sg-notes-export"><label className="sg-field"><span className="sg-sr-only">笔记导出格式</span><select className="sg-input" aria-label="笔记导出格式" value={format} onChange={e => setFormat(e.target.value as typeof format)}><option value="markdown">Markdown 笔记</option><option value="bibtex">BibTeX 书目</option><option value="ris">RIS 书目</option></select></label><button className="sg-btn sg-btn--ghost" disabled={busy || loading || !data?.total} onClick={async () => {
      setBusy(true); setNotice(""); setError("");
      try { await downloadNotes(format, scope, order, groupId); setNotice("已导出当前筛选的全部记录。书目按论文去重，批注仅写入 Markdown。"); }
      catch (cause) { setError(cause instanceof Error ? cause.message : "导出失败，请重试。"); }
      finally { setBusy(false); }
    }}>{busy && !editing ? "处理中…" : "导出"}</button></div>
    <p className="sg-help">导出当前筛选的全部笔记；书目包含这些笔记关联的论文。</p>
    {loading ? <p role="status">处理中 · 正在读取笔记…</p> : null}
    {error ? <div className="sg-error" role="alert"><p>{error}</p><button className="sg-btn sg-btn--text" onClick={() => void load()}>刷新笔记</button></div> : null}
    {notice ? <p role="status">{notice}</p> : null}
    {data && !loading ? <p className="sg-help">共 {data.total} 条证据笔记</p> : null}
    {!loading && data?.total === 0 ? <p className="sg-notes-empty">还没有收藏依据。展开回答中的“查看本段原文依据”，点击“收藏原文依据”。只有原文和段落位置校验通过的依据才会保存。</p> : null}
    {data?.items.map(note => <article className="sg-evidence-note" key={note.id} data-note-id={note.id}>
      <h3>{note.paper.title || note.paper.arxiv_id || "标题未识别"}</h3><p className="sg-help">收藏于 {new Date(note.created_at).toLocaleString("zh-CN")}{note.version > 1 ? ` · 批注更新于 ${new Date(note.updated_at).toLocaleString("zh-CN")}` : ""}</p>
      {groupId ? <button className="sg-btn sg-btn--text" disabled={busy || !!editing} onClick={async () => { setBusy(true); try { await workspaceRequest(`/groups/${groupId}/notes/${note.id}`, { method: "DELETE" }); notesChanged(); } catch (cause) { setError(cause instanceof Error ? cause.message : "移出分组失败。"); } finally { setBusy(false); } }}>从本组移除（保留原笔记）</button> : null}
      <h4>原文依据</h4><blockquote>{note.source.quote}</blockquote>
      {note.source_available ? <AnchorTag anchor={note.source.anchor} location={note.source.location} /> : <p className="sg-error">{note.source_status}</p>}
      <p className="sg-notes-provenance"><span className={note.source_available ? "sg-evidence-source" : "sg-tag sg-tag--warning"}>{note.source_available ? "原文可定位 · 段落" : "来源不可用"}</span><span className="sg-evidence-review">人工核对：未记录</span></p>
      {editing?.id === note.id ? <form onSubmit={async e => {
        e.preventDefault(); setBusy(true); setError("");
        try { await workspacePost(`/notes/${note.id}`, { annotation: draft, expected_version: editing.version }, "PATCH"); setEditing(null); setNotice("个人批注已保存，原文依据未更改。"); notesChanged(); }
        catch (cause) { setError(cause instanceof Error ? cause.message : "批注保存失败，请重试。"); }
        finally { setBusy(false); }
      }}><label className="sg-field">个人批注（个人判断）<textarea className="sg-input" aria-label="个人批注" value={draft} maxLength={10000} rows={4} onChange={e => setDraft(e.target.value)} /></label><div className="sg-form"><button className="sg-btn" disabled={busy}>保存批注</button><button type="button" className="sg-btn sg-btn--ghost" disabled={busy} onClick={() => setEditing(null)}>取消编辑</button></div></form>
        : <><h4>个人批注（个人判断）</h4><p className="sg-personal-annotation">{note.annotation || "尚未添加个人批注。"}</p><button type="button" className="sg-btn sg-btn--text" disabled={!!editing || busy} onClick={() => { setEditing(note); setDraft(note.annotation); setNotice(""); }}>编辑个人批注</button></>}
    </article>)}
    {data && data.total_pages > 1 ? <div className="sg-form"><button className="sg-btn sg-btn--ghost" disabled={page <= 1 || loading || !!editing} onClick={() => setPage(p => p - 1)}>上一页笔记</button><span>{page} / {data.total_pages}</span><button className="sg-btn sg-btn--ghost" disabled={!data.has_next || loading || !!editing} onClick={() => setPage(p => p + 1)}>下一页笔记</button></div> : null}
  </section>;
}
