import type { Anchor, EvidenceLocation } from "@/lib/types";
import AnchorTag from "./AnchorTag";
import SaveEvidenceButton from "./SaveEvidenceButton";

type Source = { quote: string; anchor: Anchor; location?: EvidenceLocation };
type Retrieval = {
  method?: string;
  paper_evidence_counts?: Record<string, number>;
  paper_titles?: Record<string, string>;
  retrieval?: { paper_id: string; method: string }[];
  query_rewrite?: { status?: string };
  formula_validation?: { blocked_count: number };
};
export interface ResearchAnswer {
  kind: "research_answer";
  schema_version: string;
  refused: boolean;
  paragraphs: { text: string; kind: string; citations: (Source & { evidence_id: string })[] }[];
  calculations: { label: string; operation: string; unit: string; result: string; operands: (Source & { label: string; value: string })[] }[];
  metadata?: { retrieval?: Retrieval; independent_review?: {status: string; checked: number} | null };
}

function methodLabel(method?: string) {
  if (method === "hybrid") return "混合检索";
  if (method === "vector") return "向量检索";
  if (method === "lexical-fallback") return "已回退到词法检索";
  return method?.startsWith("lexical") ? "词法检索" : "";
}

function Coverage({ answer }: { answer: ResearchAnswer }) {
  const info = answer.metadata?.retrieval;
  const papers = Object.entries(info?.paper_evidence_counts ?? {});
  if (!info || !papers.length) return null;
  const cited = new Set([
    ...answer.paragraphs.flatMap(p => p.citations.map(c => c.anchor.paper_id)),
    ...answer.calculations.flatMap(c => c.operands.map(o => o.anchor.paper_id)),
  ]);
  const routes = new Map(info.retrieval?.map(r => [r.paper_id, r.method]));
  const used = papers.filter(([id]) => cited.has(id)).length;
  const fallback = papers.filter(([id]) => routes.get(id) === "lexical-fallback").length;
  const mode = fallback && fallback < papers.length ? `${fallback} 篇回退到词法检索` : methodLabel(info.method);
  const blocked = info.formula_validation?.blocked_count ?? 0;
  return <>
    <details className="sg-coverage">
      <summary>引用覆盖 {used}/{papers.length} 篇{mode && ` · ${mode}`}</summary>
      <ul>{papers.map(([id, count], index) => <li key={id}>
        <span>{info.paper_titles?.[id] || `论文 ${index + 1}`}</span>
        <small>{cited.has(id) ? "已引用" : count ? "检索到候选原文，未引用" : "未检索到可用原文"}
          {routes.has(id) && ` · ${methodLabel(routes.get(id))}`}</small>
      </li>)}</ul>
      {blocked > 0 && <p>已排除 {blocked} 条含未核对公式的候选依据。</p>}
    </details>
    {info.query_rewrite?.status === "discarded" && <p className="sg-paper-card__meta">双语补检未完成，本次仅使用已有检索结果。</p>}
    {!answer.refused && used < papers.length && <p className="sg-paper-card__meta">部分论文未被引用，请勿将结论推广至全部所选论文。</p>}
  </>;
}

export default function ResearchAnswerView({ answer }: { answer: ResearchAnswer }) {
  function sourceView(source: Source) {
    const title = answer.metadata?.retrieval?.paper_titles?.[source.anchor.paper_id];
    return <>
      {title && <strong className="sg-source-title">{title}</strong>}
      <blockquote>{source.quote}</blockquote>
      <AnchorTag anchor={source.anchor} location={source.location} />
      <SaveEvidenceButton anchor={source.anchor} quote={source.quote} />
    </>;
  }

  return <div className="sg-qa">
    <span className={`sg-tag ${answer.refused ? "sg-tag--warning" : "sg-tag--success"}`}>
      {answer.refused ? "证据不足或题设需要纠正" : "依据原文回答"}
    </span>
    {answer.metadata?.independent_review?.status === "passed" && <p className="sg-help">
      模型已复核 {answer.metadata.independent_review.checked} 段引文，尚未经人工核对。
    </p>}
    <Coverage answer={answer} />
    {answer.paragraphs.map((paragraph, i) => <div className="sg-writing-paragraph" key={i}>
      <p className="sg-prose">{paragraph.text}</p>
      {paragraph.citations.length > 0 && <details>
        <summary>查看本段原文依据（{paragraph.citations.length}）</summary>
        {paragraph.citations.map((citation, j) => <div key={j}>{sourceView(citation)}</div>)}
      </details>}
    </div>)}
    {answer.calculations.map((calculation, i) => {
      const [current, baseline] = calculation.operands;
      const percent = calculation.operation === "increase_percent";
      const ratio = calculation.operation === "ratio";
      return <section className="sg-note" key={i}>
        <h4>{calculation.label}</h4>
        <p><strong>{ratio || percent ? "约 " : ""}{calculation.result} {ratio ? "倍" : percent ? "%" : calculation.unit}</strong></p>
        <p>{percent ? `(${current.value} − ${baseline.value}) ÷ |${baseline.value}| × 100%`
          : `${current.value} ${ratio ? "÷" : "−"} ${baseline.value}`}</p>
        <p className="sg-paper-card__meta">根据下方原文数据计算，结果可能未直接写在论文中。</p>
        {calculation.operands.map((operand, j) => <details key={j}>
          <summary>{operand.label}：{operand.value} {calculation.unit}</summary>
          {sourceView(operand)}
        </details>)}
      </section>;
    })}
    <details>
      <summary>诊断与核对范围</summary>
      <p>系统检查引用原文、数字与计算过程。语义归纳和实验条件仍需对照原文复核。</p>
      <pre className="sg-code">{JSON.stringify(answer.metadata, null, 2)}</pre>
    </details>
  </div>;
}
