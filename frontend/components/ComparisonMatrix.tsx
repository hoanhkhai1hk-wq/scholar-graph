"use client";
import { useEffect, useState } from "react";
import type { EvidenceNote } from "@/lib/evidence-notes";
import { workspaceRequest } from "@/lib/workspace";
import AnchorTag from "./AnchorTag";
import SaveEvidenceButton from "./SaveEvidenceButton";

type Matrix = { group_version: number; generated_at: string; scope: string; columns: { key: string; label: string }[];
  rows: { paper: { id: string; title: string | null }; cells: Record<string, { status: string; text: string | null; citations: EvidenceNote["source"][] }> }[] };
export default function ComparisonMatrix({ groupId }: { groupId: string }) {
  const [value, setValue] = useState<Matrix | null>(null), [busy, setBusy] = useState(false), [error, setError] = useState("");
  useEffect(() => { setValue(null); setError(""); }, [groupId]);
  return <section className="sg-comparison-matrix"><div className="sg-section__head"><h2 className="sg-section__title">文献比较矩阵</h2><button className="sg-btn" disabled={busy} onClick={async () => { setBusy(true); setError(""); try { setValue(await workspaceRequest<Matrix>(`/groups/${groupId}/matrix`)); } catch (cause) { setValue(null); setError(cause instanceof Error ? cause.message : "矩阵读取失败，请重试。"); } finally { setBusy(false); } }}>{busy ? "处理中 · 核对原文…" : value ? "重新核对来源" : "生成比较矩阵"}</button></div>
    <p className="sg-help">按现有原文摘录整理。每个非空单元格附回源依据；分类和跨论文可比性仍待人工核对，不代表自动判定优劣。</p>
    {error ? <p role="alert" className="sg-error">{error}</p> : null}
    {!value && !busy && !error ? <p>从分组已保存的论文材料生成，无需重新选篇。</p> : null}
    {value ? <><p role="status">已整理 {value.rows.length} 篇 · {new Date(value.generated_at).toLocaleString("zh-CN")}</p><div className="sg-matrix-scroll" tabIndex={0} role="region" aria-label="文献比较表格，可横向滚动"><table className="sg-table sg-matrix-table"><thead><tr><th scope="col">论文</th>{value.columns.map(c => <th scope="col" key={c.key}>{c.label}</th>)}</tr></thead><tbody>{value.rows.map(row => <tr key={row.paper.id}><th scope="row">{row.paper.title || row.paper.id}</th>{value.columns.map(column => { const cell = row.cells[column.key]; return <td key={column.key} data-field={column.key} data-status={cell.status}>{cell.text ? <><span className="sg-tag">原文摘录 · 待核对归类</span><p className="sg-matrix-excerpt">{cell.text}</p>{cell.citations.map((source, i) => <details key={i}><summary>查看来源依据</summary><blockquote>{source.quote}</blockquote><AnchorTag anchor={source.anchor} location={source.location} /><SaveEvidenceButton anchor={source.anchor} quote={source.quote} /></details>)}</> : <span className="sg-matrix-pending">待核对 · 未取得可回源依据</span>}</td>; })}</tr>)}</tbody></table></div></> : null}
  </section>;
}
