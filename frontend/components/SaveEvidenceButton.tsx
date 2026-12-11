"use client";

import Link from "next/link";
import { useContext, useState } from "react";
import { ResearchGroupContext } from "@/lib/research-groups";
import type { Anchor } from "@/lib/types";
import { workspacePost } from "@/lib/workspace";
import { notesChanged } from "@/lib/evidence-notes";

export default function SaveEvidenceButton({ anchor, quote }: { anchor: Anchor; quote?: string }) {
  const groupId = useContext(ResearchGroupContext);
  const [busy, setBusy] = useState(false), [saved, setSaved] = useState(false), [error, setError] = useState("");
  return <div className="sg-evidence-save"><button type="button" className="sg-btn sg-btn--text" disabled={busy || saved} onClick={async () => {
    setBusy(true); setError("");
    try {
      await workspacePost("/notes", { paper_id: anchor.paper_id, chunk_id: anchor.chunk_id, page_number: anchor.page_number, ...(quote === undefined ? {} : { quote }), ...(groupId ? { group_id: groupId } : {}) });
      setSaved(true); notesChanged();
    } catch (cause) { setError(cause instanceof Error ? cause.message : "收藏未保存，请重试。"); }
    finally { setBusy(false); }
  }}>{busy ? "处理中 · 核对原文…" : saved ? "已收藏原文依据" : "收藏原文依据"}</button>
    {saved ? <Link href={`/read/${encodeURIComponent(anchor.paper_id)}?panel=notes`}>查看证据笔记</Link> : null}
    {error ? <p className="sg-error" role="alert">{error}</p> : null}
  </div>;
}
