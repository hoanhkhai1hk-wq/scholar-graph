"use client";
import { useMemo, useState } from "react";
import type { GraphView } from "@/lib/types";
import AnchorTag from "./AnchorTag";

const pageSize = 25;
export default function GraphTimeline({ graph }: {graph: GraphView}) {
  const [year, setYear] = useState("all");
  const [page, setPage] = useState(0);
  const nodes = useMemo(() => new Map(graph.nodes.map(n => [n.paper_id, n])), [graph]);
  const years = useMemo(() => {
    const counts = new Map<string, number>();
    for (const edge of graph.edges) {
      if (edge.status !== "verified" || !edge.anchor) continue;
      const key = String(nodes.get(edge.from_paper_id)?.year ?? "未知年份");
      counts.set(key, (counts.get(key) ?? 0) + 1);
    }
    return Array.from(counts).sort(([a],[b]) => a.localeCompare(b));
  }, [graph, nodes]);
  const edges = useMemo(() => year === "all" ? graph.edges :
    graph.edges.filter(e => e.status === "verified" && e.anchor &&
      String(nodes.get(e.from_paper_id)?.year ?? "未知年份") === year), [year, graph, nodes]);
  const start = page * pageSize;
  function change(value: string) { setYear(value); setPage(0); }
  return <section className="sg-section sg-graph-history">
    <h2 className="sg-section__title">逐条查证引用</h2>
    {years.length > 0 && <>
      <p className="sg-help">按引用方的发表年份查看已核对的原文。数字表示引文位置数，同一对论文可能有多处引文。</p>
      <div className="sg-segments" role="group" aria-label="引用时间线">
        <button aria-pressed={year === "all"} onClick={() => change("all")}>全部记录</button>
        {years.map(([key, count]) => <button key={key} aria-pressed={year === key} onClick={() => change(key)}>{key} · {count}</button>)}
      </div>
    </>}
    {edges.length ? <>
      <div className="sg-history-nav">
        <span role="status">第 {start+1}–{Math.min(start+pageSize,edges.length)} 条，共 {edges.length} 条</span>
        {edges.length > pageSize && <><button className="sg-btn sg-btn--ghost" disabled={!page} onClick={() => setPage(page-1)}>上一页</button>
        <button className="sg-btn sg-btn--ghost" disabled={start+pageSize >= edges.length} onClick={() => setPage(page+1)}>下一页</button></>}
      </div>
      <table className="sg-table"><thead><tr><th>引用论文</th><th>被引论文</th><th>原文依据</th></tr></thead>
        <tbody>{edges.slice(start,start+pageSize).map((e, i) => <tr key={start+i}>
          {[e.from_paper_id,e.to_paper_id].map((id,j) => <td key={j}>{nodes.get(id)?.title || id}</td>)}
          <td>{e.status === "verified" && e.anchor ? <AnchorTag anchor={e.anchor} /> : "尚未核对"}</td>
        </tr>)}</tbody>
      </table>
    </> : <p>当前集合没有匹配出的引用关系，可以增加同一研究方向的论文。</p>}
  </section>;
}
