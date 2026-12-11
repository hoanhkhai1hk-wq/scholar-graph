"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { useCallback, useEffect, useRef, useState } from "react";
import { getPaperViews, workspacePost, workspaceRequest, type PaperView } from "@/lib/workspace";
import type { Paged } from "@/lib/types";
import { readingHistory, readPreference, savePreference, type ReadingHistory } from "@/lib/reading-preferences";
import VersionResolution from "./VersionResolution";
import EmptyState from "./EmptyState";
import AsyncStatus from "./AsyncStatus";

type ReadingFilter = "all" | "recent" | "unread" | "notes";
export default function PaperLibrary() {
  const searchQuery = useSearchParams().get("q") ?? "";
  const [focused, setFocused] = useState("");
  const previewTrigger = useRef<HTMLButtonElement | null>(null), previewScroll = useRef(0);
  const [data, setData] = useState<Paged<PaperView> | null>(null);
  const [query, setQuery] = useState(searchQuery), [page, setPage] = useState(1), [trash, setTrash] = useState(false);
  const [filter, setFilter] = useState<ReadingFilter>("all");
  const [density, setDensity] = useState<"compact" | "comfortable">("compact");
  const [previewOpen, setPreviewOpen] = useState(true);
  const [history, setHistory] = useState<ReadingHistory>({});
  const [error, setError] = useState(""), [loading, setLoading] = useState(true), [busy, setBusy] = useState("");
  const [editing, setEditing] = useState<PaperView | null>(null), [deleting, setDeleting] = useState<PaperView | null>(null);
  const dialog = useRef<HTMLDialogElement>(null);
  const [notice, setNotice] = useState("");
  const generation = useRef(0);
  useEffect(() => { setQuery(searchQuery); setPage(1); }, [searchQuery]);
  useEffect(() => {
    setDensity(readPreference(localStorage, "sg.library.density") === "comfortable" ? "comfortable" : "compact");
    setPreviewOpen(readPreference(localStorage, "sg.library.preview") !== "closed");
  }, []);
  const load = useCallback(async () => {
    const current = ++generation.current;
    setLoading(true);
    try {
      const size = filter === "all" ? 20 : 100;
      const first = await getPaperViews(`?page=${filter === "all" ? page : 1}&page_size=${size}&archived=${trash}&title=${encodeURIComponent(query)}`);
      let value = first;
      if (filter !== "all") {
        // Read-only metadata pagination: a local filter must cover the entire library.
        const items = [...first.items];
        for (let next = 2; items.length < first.total; next++) {
          if (generation.current !== current) return;
          const batch = await getPaperViews(`?page=${next}&page_size=100&archived=${trash}&title=${encodeURIComponent(query)}`);
          if (!batch.items.length) break;
          items.push(...batch.items);
        }
        const saved = readingHistory(localStorage, items.map(view => view.paper.id));
        const noted = filter === "notes" ? new Set((await workspaceRequest<{ items: { paper_id: string }[] }>("/notes/papers")).items.map(item => item.paper_id)) : new Set<string>();
        const selected = items.filter(view => filter === "notes" ? noted.has(view.paper.id) : filter === "recent" ? !!saved[view.paper.id] : !saved[view.paper.id]);
        if (filter === "recent") selected.sort((a, b) => saved[b.paper.id].openedAt - saved[a.paper.id].openedAt);
        const pages = Math.max(1, Math.ceil(selected.length / 20));
        if (page > pages) { setPage(pages); return; }
        value = { ...first, items: selected.slice((page - 1) * 20, page * 20), total: selected.length, page, page_size: 20, total_pages: pages, has_next: page < pages };
      }
      if (generation.current === current) {
        setData(value);
        setHistory(readingHistory(localStorage, value.items.map(view => view.paper.id)));
        setError("");
      }
    } catch (cause) { if (generation.current === current) setError(cause instanceof Error ? cause.message : "论文库加载失败。"); }
    finally { if (generation.current === current) setLoading(false); }
  }, [page, trash, query, filter]);
  useEffect(() => { const timer = setTimeout(() => void load(), 250); return () => clearTimeout(timer); }, [load]);
  useEffect(() => {
    const refresh = () => void load();
    window.addEventListener("focus", refresh); window.addEventListener("storage", refresh);
    return () => { window.removeEventListener("focus", refresh); window.removeEventListener("storage", refresh); };
  }, [load]);
  useEffect(() => { if ((editing || deleting) && !dialog.current?.open) dialog.current?.showModal(); }, [editing, deleting]);
  useEffect(() => {
    function closeMenus(event: MouseEvent | KeyboardEvent) {
      document.querySelectorAll<HTMLDetailsElement>("details.sg-paper-more[open]").forEach(menu => {
        if (event instanceof KeyboardEvent && event.key === "Escape") { menu.open = false; menu.querySelector("summary")?.focus(); }
        else if (event instanceof MouseEvent && !menu.contains(event.target as Node)) menu.open = false;
      });
    }
    document.addEventListener("click", closeMenus); document.addEventListener("keydown", closeMenus);
    return () => { document.removeEventListener("click", closeMenus); document.removeEventListener("keydown", closeMenus); };
  }, []);
  async function action(view: PaperView, kind: "restore" | "delete" | "enrich") {
    setBusy(view.paper.id); setError(""); setNotice("");
    try {
      if (kind === "delete") await workspaceRequest(`/papers/${view.paper.id}`, { method: "DELETE" });
      else { const result = await workspacePost<{ enrichment_notice?: string }>(`/papers/${view.paper.id}/${kind}`, {}); if (kind === "enrich") setNotice(result.enrichment_notice ?? "已取得原文提取结果，请核对信息与缺失项。"); }
      setDeleting(null); dialog.current?.close(); await load();
    } catch (cause) { setError(cause instanceof Error ? cause.message : "操作未完成。"); }
    finally { setBusy(""); }
  }
  const preview = data?.items.find(view => view.paper.id === focused) ?? data?.items[0];
  function togglePreview() { const next = !previewOpen; setPreviewOpen(next); savePreference(localStorage, "sg.library.preview", next ? "open" : "closed"); }
  function showPreview(view: PaperView, button: HTMLButtonElement) {
    previewTrigger.current = button; previewScroll.current = window.scrollY; setFocused(view.paper.id); setPreviewOpen(true);
    savePreference(localStorage, "sg.library.preview", "open");
    if (matchMedia("(max-width: 760px)").matches) requestAnimationFrame(() => {
      const pane = document.getElementById("paper-preview"); pane?.scrollIntoView({ block: "start" }); pane?.focus({ preventScroll: true });
    });
  }
  function changeDensity(value: "compact" | "comfortable") { setDensity(value); savePreference(localStorage, "sg.library.density", value); }
  const empty = data && !data.items.length;
  return <main className="sg-shell sg-library--refined" data-density={density}>
    <header className="sg-library-heading"><div><h1 className="sg-title">{trash ? "回收站" : "论文库"}</h1><p className="sg-library-caption">阅读材料与原文依据</p></div><Link href="/qa" className="sg-btn sg-btn--text">跨篇研究</Link></header>
    <div className="sg-library-toolbar" role="region" aria-label="论文库工具栏">
      <label className="sg-library-search"><span className="sg-sr-only">搜索论文</span><input id="library-search" className="sg-input" type="search" aria-label="搜索论文" placeholder="搜索论文标题" value={query} onChange={event => { setQuery(event.target.value); setPage(1); }} /></label>
      <label className="sg-library-filter"><span className="sg-sr-only">阅读状态筛选</span><select aria-label="阅读状态筛选" className="sg-input" value={filter} title="最近阅读和待读依据本浏览器记录；已做笔记依据保存的证据笔记" onChange={event => { setFilter(event.target.value as ReadingFilter); setPage(1); }}><option value="all">全部论文</option><option value="recent">最近阅读 · 本机</option><option value="unread">待读 · 本机</option><option value="notes">已做笔记</option></select></label>
      <div className="sg-density-switch" role="group" aria-label="列表密度"><button type="button" aria-pressed={density === "compact"} onClick={() => changeDensity("compact")}>紧凑</button><button type="button" aria-pressed={density === "comfortable"} onClick={() => changeDensity("comfortable")}>舒适</button></div>
      <Link href="/upload" className="sg-btn">上传论文</Link>
    </div>
    <div className="sg-library-meta"><span>{loading ? "处理中 · 正在读取论文" : `${data?.total ?? 0} 篇${filter === "notes" ? " · 已做笔记" : filter !== "all" ? " · 按本机阅读记录筛选" : ""}`}</span><div><button className="sg-btn sg-btn--text" aria-expanded={previewOpen} aria-controls="paper-preview" onClick={togglePreview}>{previewOpen ? "收起摘要" : "展开摘要"}</button><button className="sg-btn sg-btn--text" aria-pressed={trash} onClick={() => { setTrash(!trash); setPage(1); }}>{trash ? "返回论文库" : "回收站"}</button><button className="sg-btn sg-btn--text" disabled={loading} onClick={() => void load()}>刷新</button></div></div>
    {error ? <div className="sg-error" role="alert"><p>{error}</p><div className="sg-form"><button className="sg-btn sg-btn--ghost" onClick={() => void load()}>重试读取论文库</button><Link href="/settings">检查服务状态</Link></div></div> : null}
    {notice ? <p role="status" className="sg-note">{notice}</p> : null}
    {loading && !data ? <AsyncStatus label="处理中 · 正在读取论文材料…" rows={6} /> : null}
    {empty ? <EmptyState title={filter === "notes" ? "当前筛选下还没有证据笔记" : filter === "recent" ? "还没有本机阅读记录" : filter === "unread" ? "当前材料均有本机阅读记录" : trash ? "回收站为空" : query ? "没有匹配的论文" : "论文库为空"} hint={filter === "notes" ? "在回答的原文依据中收藏段落，即可按笔记筛选论文。" : filter !== "all" ? "筛选仅依据本浏览器保存的阅读记录，不代表所有设备上的阅读情况。" : "可以调整搜索词，或导入论文后开始阅读。"} /> : null}
    {data && !empty ? <div className={`sg-library-workbench${previewOpen ? "" : " is-preview-closed"}`}>
      <section className="sg-library-materials" aria-label="论文材料列表" aria-busy={loading}>
        <div className="sg-card-list">{data.items.map(view => <article className={`sg-paper-card${previewOpen && preview?.paper.id === view.paper.id ? " is-previewed" : ""}`} key={view.paper.id} data-paper-id={view.paper.id}>
          <div className="sg-paper-card__body"><h2 className="sg-paper-card__title"><Link href={`/read/${view.paper.id}`} title={view.paper.title ?? undefined}>{view.paper.title || view.paper.arxiv_id || `信息待补齐的论文 · ${view.paper.page_count} 页`}</Link></h2>
            <p className="sg-paper-card__meta sg-paper-authors-line" title={view.paper.authors.join("、")}>{view.paper.authors.slice(0, 3).join("、") || "作者信息待补齐"}{view.paper.authors.length > 3 ? ` 等 ${view.paper.authors.length} 位作者` : ""}</p>
            <div className="sg-paper-row-meta"><span>{view.paper.year ?? "年份待补齐"}</span><span>{view.paper.page_count} 页{view.paper.version ? ` · ${view.paper.version}` : ""}</span><span className="sg-reading-status" data-reading-status={history[view.paper.id] ? "reading" : "unread"}>{history[view.paper.id] ? `读至第 ${history[view.paper.id].page} 页` : "本机未读"}</span>{view.missing_fields.length ? <span className="sg-tag sg-tag--warning">基础信息待补齐</span> : null}</div>
          </div>
          <div className="sg-paper-card__actions">{trash ? <button className="sg-btn" disabled={busy === view.paper.id} onClick={() => void action(view, "restore")}>恢复论文</button> : <><Link href={`/read/${view.paper.id}`} className="sg-btn sg-btn--text">阅读原文</Link><button type="button" className="sg-btn sg-btn--text" aria-label={`预览：${view.paper.title ?? view.paper.arxiv_id ?? "论文"}`} onClick={event => showPreview(view, event.currentTarget)}>预览</button><details className="sg-paper-more"><summary>更多</summary><div className="sg-paper-more__menu"><Link href={`/qa?paper=${view.paper.id}`}>针对本篇提问</Link><Link href={`/papers/${view.paper.id}`}>查看解析详情</Link><button disabled={!!busy} onClick={() => setEditing(view)}>编辑论文信息</button><button disabled={!!busy} onClick={() => void action(view, "enrich")}>{busy === view.paper.id ? "处理中…" : "补齐原文信息"}</button><VersionResolution paperId={view.paper.id} onResolved={load} /><details><summary>全部作者与材料信息</summary><p>{view.paper.authors.join("、") || "作者未识别"}</p><p>{view.paper.has_text_layer ? "文本 PDF" : "扫描 PDF"}</p></details><button className="sg-more-danger" disabled={!!busy} onClick={() => setDeleting(view)}>移入回收站</button></div></details></>}</div>
        </article>)}</div>
        <div className="sg-library-pagination"><button className="sg-btn sg-btn--ghost" disabled={loading || page <= 1} onClick={() => setPage(page - 1)}>上一页</button><span>第 {page} / {Math.max(1, Math.ceil(data.total / 20))} 页</span><button className="sg-btn sg-btn--ghost" disabled={loading || page * 20 >= data.total} onClick={() => setPage(page + 1)}>下一页</button></div>
      </section>
      {preview && previewOpen ? <aside id="paper-preview" tabIndex={-1} className="sg-library-preview" aria-label="论文预览"><div className="sg-preview-sheet"><div className="sg-preview-heading"><span>原文摘要</span><button className="sg-btn sg-btn--text" onClick={togglePreview}>收起</button></div><h3>{preview.paper.title ?? preview.paper.arxiv_id ?? "标题信息待补齐"}</h3><p className="sg-paper-card__meta">{preview.paper.year ?? "年份待补齐"} · {preview.paper.page_count} 页</p><p className="sg-preview-abstract">{preview.paper.abstract ?? "这篇论文尚未提取摘要，可打开原文或补齐信息后查看。"}</p><div className="sg-form"><Link href={`/read/${preview.paper.id}`} className="sg-btn">打开阅读器</Link><Link href={`/papers/${preview.paper.id}`} className="sg-btn sg-btn--text">解析详情</Link></div><button className="sg-btn sg-btn--ghost sg-preview-return" onClick={() => { window.scrollTo({ top: previewScroll.current }); previewTrigger.current?.focus({ preventScroll: true }); }}>返回材料列表</button></div><p>原文摘要，非模型生成总结。阅读状态仅来自本机记录。</p></aside> : null}
    </div> : null}
    <dialog ref={dialog} className="sg-edit-dialog" onCancel={() => { setEditing(null); setDeleting(null); }}>{editing ? <form onSubmit={async event => {
      event.preventDefault(); const fields = new FormData(event.currentTarget); setBusy(editing.paper.id);
      try { await workspacePost(`/papers/${editing.paper.id}`, { title: String(fields.get("title")).trim() || null, authors: String(fields.get("authors")).split("\n").map(s => s.trim()).filter(Boolean), institutions: String(fields.get("institutions")).split("\n").map(s => s.trim()).filter(Boolean), abstract: String(fields.get("abstract")).trim() || null, year: fields.get("year") ? Number(fields.get("year")) : null }, "PATCH"); setEditing(null); dialog.current?.close(); await load(); }
      catch (cause) { setError(cause instanceof Error ? cause.message : "信息未保存。"); } finally { setBusy(""); }
    }}><h2 className="sg-section__title">编辑论文信息</h2>{error ? <p role="alert" className="sg-error">{error}</p> : null}<p>修正会单独保存，原始解析记录保留。</p>{([['title', '标题', editing.paper.title ?? ''], ['authors', '作者（每行一人，按原文顺序）', editing.paper.authors.join('\n')], ['institutions', '机构（每行一项）', editing.paper.institutions.join('\n')], ['abstract', '摘要', editing.paper.abstract ?? '']] as const).map(([name, label, value]) => <label className="sg-field" key={`${editing.paper.id}-${name}`}>{label}<textarea className="sg-input" name={name} aria-label={label} defaultValue={value} rows={name === "abstract" ? 5 : 2} /></label>)}<label className="sg-field">年份<input className="sg-input" name="year" type="number" min="1" max="9999" defaultValue={editing.paper.year ?? ""} /></label><div className="sg-form"><button className="sg-btn" disabled={!!busy}>保存修正</button><button type="button" className="sg-btn sg-btn--ghost" onClick={() => { setEditing(null); dialog.current?.close(); }}>取消</button></div></form> : deleting ? <><h2 className="sg-section__title">移入回收站？</h2><p>{deleting.paper.title ?? deleting.paper.arxiv_id ?? "这篇论文"}</p><p>原件和历史不会删除，可随时从回收站恢复。</p><div className="sg-form"><button className="sg-btn" disabled={!!busy} onClick={() => void action(deleting, "delete")}>移入回收站</button><button className="sg-btn sg-btn--ghost" onClick={() => { setDeleting(null); dialog.current?.close(); }}>取消</button></div></> : null}</dialog>
  </main>;
}
