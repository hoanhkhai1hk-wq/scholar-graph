/** Browser-only reading metadata. Original PDF page keys remain compatible. */
type LocalStore = Pick<Storage, "getItem" | "setItem">;
export type ReadingHistory = Record<string, { page: number; openedAt: number }>;
const VISITS_KEY = "sg.reading.lastOpened";

export function readPreference(storage: LocalStore, key: string): string | null {
  try { return storage.getItem(key); } catch { return null; }
}
export function savePreference(storage: LocalStore, key: string, value: string): void {
  try { storage.setItem(key, value); } catch { /* The current layout remains usable without storage. */ }
}
export function readingHistory(storage: LocalStore, ids: string[]): ReadingHistory {
  let visits: Record<string, unknown> = {};
  try { const value = JSON.parse(storage.getItem(VISITS_KEY) ?? "{}"); if (value && typeof value === "object" && !Array.isArray(value)) visits = value; } catch { /* Legacy pages still count without timestamps. */ }
  return Object.fromEntries(ids.flatMap(id => {
    const raw = readPreference(storage, `sg.reading.${id}`);
    const page = raw && /^\d+$/.test(raw) ? Number(raw) : 0;
    const time = visits[id];
    const openedAt = typeof time === "number" && Number.isFinite(time) && time > 0 ? time : 0;
    return page > 0 && Number.isSafeInteger(page) ? [[id, { page, openedAt }]] : [];
  }));
}
export function recordReadingVisit(storage: LocalStore, id: string, page: number, now = Date.now()): void {
  if (!Number.isSafeInteger(page) || page < 1) return;
  let visits: Record<string, unknown> = {};
  try { const value = JSON.parse(storage.getItem(VISITS_KEY) ?? "{}"); if (value && typeof value === "object" && !Array.isArray(value)) visits = value; } catch { /* Start with actual current history. */ }
  savePreference(storage, `sg.reading.${id}`, String(page));
  savePreference(storage, VISITS_KEY, JSON.stringify(Object.fromEntries(
    Object.entries({ ...visits, [id]: now }).filter(([, time]) => typeof time === "number" && Number.isFinite(time))
      .sort((a, b) => Number(b[1]) - Number(a[1])).slice(0, 5000))));
}
export function panelWidth(value: string | null, fallback: number, min: number, max: number): number {
  const width = value?.trim() ? Number(value) : NaN;
  return Number.isFinite(width) ? Math.min(max, Math.max(min, width)) : fallback;
}
