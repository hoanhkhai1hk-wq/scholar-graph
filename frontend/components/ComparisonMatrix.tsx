"use client";
import { useEffect, useState, useRef } from "react";
import type { EvidenceNote } from "@/lib/evidence-notes";
import { workspaceRequest } from "@/lib/workspace";
import AnchorTag from "./AnchorTag";
import SaveEvidenceButton from "./SaveEvidenceButton";

const verdicts = {
  opposite: "观点方向相反，待复核",
  different: "实验条件不一致",
  pending: "缺少可核对的条件",
  matched_labels: "数据集和指标名称相符",
};
type Check = {left: number; right: number; status: keyof typeof verdicts; different: string[]; missing: string[];
  datasets: (string | null)[]; metrics: (string | null)[]; subject: string | null;
  claims?: ({subject: string; direction: "up" | "down"; excerpt: string} | null)[];
  conditions?: Record<string,string[]>[]};
type Matrix = { checks?: Check[]; group_version: number; generated_at: string; scope: string; columns: { key: string; label: string }[];
  rows: { paper: { id: string; title: string | null }; cells: Record<string, { status: string; text: string | null; citations: EvidenceNote["source"][] }> }[] };
export function PairReview({ matrix }: { matrix: Matrix }) {
  const [selected, setSelected] = useState(0);
  const checks = matrix.checks ?? [];
  const check = checks[selected] ?? checks[0];
  if (!check) return null;
  const conflicts = checks.filter(c => c.status === "opposite").length;
  return <section className="sg-pair-review" aria-label="实验可比性">
    <div className="sg-section__head"><h3>实验可比性</h3>
      <select aria-label="选择比较的两篇论文" value={selected} onChange={e => setSelected(Number(e.target.value))}>
        {checks.map((c,i) => <option value={i} key={i}>论文 {c.left+1} 与 {c.right+1} · {verdicts[c.status]}</option>)}
      </select>
    </div>
    <p className="sg-help">已比对 {checks.length} 组摘录，{conflicts} 组指标变化方向相反。仅核对原文明确写出的条件，仍需确认训练设置与评价方式。</p>
    <strong role="status">{verdicts[check.status]}{check.subject && ` · ${check.subject}`}</strong>
    {check.different.length > 0 && <p>{check.different.join("、")}不同，不能直接比较分值。</p>}
    {check.missing.length > 0 && <p>{check.missing.join("、")}缺失或存在多个候选，暂不判断。</p>}
    <div className="sg-pair-sides">{[check.left, check.right].map((index,i) => {
      const row = matrix.rows[index];
      const claim = check.claims?.[i];
      const conditions = Object.entries(check.conditions?.[i] ?? {}).filter(([,values]) => values.length);
      return <article key={index}>
        <h4>{index+1}. {row.paper.title || row.paper.id}</h4>
        <p>{check.datasets[i] || "数据集待核对"} · {check.metrics[i] || "指标待核对"}</p>
        {conditions.length > 0 && <dl className="sg-pair-factors">{conditions.map(([key,values]) =>
          <div key={key}><dt>{key}</dt><dd>{values.join("、")}</dd></div>)}</dl>}
        {claim && <div className="sg-pair-claim">
          <strong>{claim.subject} · 指标{claim.direction === "up" ? "上升 ↑" : "下降 ↓"}</strong>
          <blockquote>{claim.excerpt}</blockquote>
          {row.cells.result.citations.slice(0,1).map(c =>
            <AnchorTag key={c.anchor.chunk_id} anchor={c.anchor} location={c.location} />)}
        </div>}
        {["dataset","result"].map(key => row.cells[key].citations.map((c,j) =>
          <details key={key+j}><summary>{key === "result" ? "结果原文" : "数据集原文"}</summary>
            <blockquote>{c.quote}</blockquote><AnchorTag anchor={c.anchor} location={c.location} />
          </details>))}
      </article>;
    })}</div>
  </section>;
}

export default function ComparisonMatrix({ groupId }: { groupId: string }) {
  const [value, setValue] = useState<Matrix | null>(null), [busy, setBusy] = useState(false), [error, setError] = useState("");
  const current = useRef(0);
  useEffect(() => {
    setValue(null); setError(""); setBusy(false);
    return () => { current.current++; };
  }, [groupId]);
  async function load() {
    const request = ++current.current;
    setBusy(true); setError("");
    try {
      const result = await workspaceRequest<Matrix>(`/groups/${groupId}/matrix`);
      if (request === current.current) setValue(result);
    } catch (cause) {
      if (request === current.current) {
        setValue(null);
        setError(cause instanceof Error ? cause.message : "矩阵读取失败，请重试。");
      }
    } finally {
      if (request === current.current) setBusy(false);
    }
  }
  return <section className="sg-comparison-matrix"><div className="sg-section__head"><h2 className="sg-section__title">文献比较矩阵</h2><button className="sg-btn" disabled={busy} onClick={load}>{busy ? "处理中 · 核对原文…" : value ? "重新核对来源" : "生成比较矩阵"}</button></div>
    <p className="sg-help">按现有原文摘录整理。每个非空单元格附回源依据；分类和跨论文可比性仍待人工核对，不代表自动判定优劣。</p>
    {error ? <p role="alert" className="sg-error">{error}</p> : null}
    {!value && !busy && !error ? <p>从分组已保存的论文材料生成，无需重新选篇。</p> : null}
    {value ? <><p role="status">已整理 {value.rows.length} 篇 · {new Date(value.generated_at).toLocaleString("zh-CN")}</p><PairReview key={value.generated_at} matrix={value} /><div className="sg-matrix-scroll" tabIndex={0} role="region" aria-label="文献比较表格，可横向滚动"><table className="sg-table sg-matrix-table"><thead><tr><th scope="col">论文</th>{value.columns.map(c => <th scope="col" key={c.key}>{c.label}</th>)}</tr></thead><tbody>{value.rows.map((row,index) => <tr key={row.paper.id}><th scope="row">{index+1}. {row.paper.title || row.paper.id}</th>{value.columns.map(column => { const cell = row.cells[column.key]; return <td key={column.key} data-field={column.key} data-status={cell.status}>{cell.text ? <><span className="sg-tag">原文摘录 · 待核对归类</span><p className="sg-matrix-excerpt">{cell.text}</p>{cell.citations.map((source, i) => <details key={i}><summary>查看来源依据</summary><blockquote>{source.quote}</blockquote><AnchorTag anchor={source.anchor} location={source.location} /><SaveEvidenceButton anchor={source.anchor} quote={source.quote} /></details>)}</> : <span className="sg-matrix-pending">待核对 · 未取得可回源依据</span>}</td>; })}</tr>)}</tbody></table></div></> : null}
  </section>;
}
