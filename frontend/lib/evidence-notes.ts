import type { Anchor, EvidenceLocation } from "./types";
import { workspaceUrl } from "./workspace";

export interface EvidenceNote {
  id: string; version: number; annotation: string; created_at: string; updated_at: string;
  human_review: "unrecorded"; source_available: boolean; source_status?: string;
  paper: { id: string; title: string | null; authors: string[]; year: number | null; doi: string | null; arxiv_id: string | null; version: string | null };
  source: { anchor: Anchor; quote: string; location: EvidenceLocation; chunk_sha256: string; file_sha256: string };
}
export interface NotedPaper { paper_id: string; title: string | null; count: number; }
export function notesChanged() { window.dispatchEvent(new Event("sg:notes-changed")); }
export async function downloadNotes(format: "markdown" | "bibtex" | "ris", paperId: string, order: string, groupId?: string) {
  const query = new URLSearchParams({ format, order, origin: window.location.origin });
  if (paperId) query.set("paper_id", paperId);
  if (groupId) query.set("group_id", groupId);
  const response = await fetch(workspaceUrl(`/notes/export?${query}`), { cache: "no-store" });
  if (!response.ok) {
    const value = await response.json().catch(() => null);
    throw new Error(value?.message ?? "导出未完成，请稍后重试。");
  }
  const blob = await response.blob(), url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url; link.download = `scholargraph-notes.${{ markdown: "md", bibtex: "bib", ris: "ris" }[format]}`;
  document.body.append(link); link.click(); link.remove();
  window.setTimeout(() => URL.revokeObjectURL(url), 1000);
}
