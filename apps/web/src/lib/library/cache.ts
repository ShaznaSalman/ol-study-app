/**
 * Offline copies of opened library files (stage 15): Cache Storage on this device only, at most
 * 50 MB, least recently opened removed first. Cleared on sign-out. Signed URLs change on every open,
 * so files are stored under a stable key per upload id, not per URL.
 */

const CACHE = "ol-library-v1";
const INDEX_KEY = "https://library.local/__index";
const LIBRARY_CACHE_LIMIT = 50 * 1024 * 1024;

type Index = Record<string, { size: number; at: number }>;
const keyFor = (id: string) => `https://library.local/file/${id}`;

async function readIndex(cache: Cache): Promise<Index> {
  try {
    const res = await cache.match(INDEX_KEY);
    return res ? ((await res.json()) as Index) : {};
  } catch {
    return {};
  }
}

/** Which entries to evict so that adding `incoming` bytes stays within the limit (oldest first). */
export function evictionOrder(index: Index, incoming: number, limit = LIBRARY_CACHE_LIMIT): string[] {
  let total = Object.values(index).reduce((s, e) => s + e.size, 0) + incoming;
  const out: string[] = [];
  for (const [id, e] of Object.entries(index).sort((a, b) => a[1].at - b[1].at)) {
    if (total <= limit) break;
    out.push(id);
    total -= e.size;
  }
  return out;
}

export async function getCachedFile(id: string): Promise<Blob | null> {
  if (typeof caches === "undefined") return null;
  try {
    const cache = await caches.open(CACHE);
    const res = await cache.match(keyFor(id));
    if (!res) return null;
    const index = await readIndex(cache);
    if (index[id]) { index[id].at = Date.now(); await cache.put(INDEX_KEY, Response.json(index)); }
    return await res.blob();
  } catch {
    return null;
  }
}

export async function putCachedFile(id: string, blob: Blob): Promise<void> {
  if (typeof caches === "undefined" || blob.size > LIBRARY_CACHE_LIMIT) return;
  try {
    const cache = await caches.open(CACHE);
    const index = await readIndex(cache);
    delete index[id];
    for (const old of evictionOrder(index, blob.size)) {
      await cache.delete(keyFor(old));
      delete index[old];
    }
    await cache.put(keyFor(id), new Response(blob, { headers: { "Content-Type": blob.type } }));
    index[id] = { size: blob.size, at: Date.now() };
    await cache.put(INDEX_KEY, Response.json(index));
  } catch {
    /* storage full or blocked: the file simply is not available offline */
  }
}

export async function removeCachedFile(id: string): Promise<void> {
  if (typeof caches === "undefined") return;
  try {
    const cache = await caches.open(CACHE);
    const index = await readIndex(cache);
    delete index[id];
    await cache.delete(keyFor(id));
    await cache.put(INDEX_KEY, Response.json(index));
  } catch { /* ignore */ }
}

