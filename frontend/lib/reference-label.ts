/** Display fallbacks only: identifiers and author labels never become a title. */
export function referenceLabel(reference: {
  title?: string | null;
  arxiv_id?: string | null;
  doi?: string | null;
  authors?: string[];
  year?: number | null;
  venue?: string | null;
}): string {
  const title = reference.title?.trim();
  if (title) return title;
  const arxiv = reference.arxiv_id?.trim();
  if (arxiv) return `arXiv: ${arxiv.replace(/^arxiv\s*:\s*/i, "")}`;
  const doi = reference.doi?.trim();
  if (doi) return `DOI: ${doi.replace(/^(?:doi:\s*|https?:\/\/(?:dx\.)?doi\.org\/)/i, "")}`;
  const authors = reference.authors?.map(name => name.trim()).filter(Boolean).join(", ");
  const details = [authors, reference.year, reference.venue?.trim()].filter(Boolean).join(" · ");
  return details ? `${details}（题名待核对）` : "参考文献信息待核对";
}
