/**
 * Option shuffling. Options are shown in a stable random order per (session, question) so a reload
 * shows the same order, while the database always receives the ORIGINAL option index.
 */

/** 32-bit FNV-1a hash of a string: a stable seed. */
function hash(text: string): number {
  let h = 0x811c9dc5;
  for (let i = 0; i < text.length; i++) {
    h ^= text.charCodeAt(i);
    h = Math.imul(h, 0x01000193) >>> 0;
  }
  return h;
}

/** Small deterministic PRNG (mulberry32). */
function rng(seed: number): () => number {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/**
 * order[displayPosition] = original option index. A Fisher-Yates permutation of 0..n-1, the same
 * for the same seed every time.
 */
export function optionOrder(seed: string, n: number): number[] {
  const order = Array.from({ length: n }, (_, i) => i);
  const next = rng(hash(seed));
  for (let i = n - 1; i > 0; i--) {
    const j = Math.floor(next() * (i + 1));
    [order[i], order[j]] = [order[j], order[i]];
  }
  return order;
}

/** The original index of the option shown at a display position. */
export function toOriginal(order: number[], displayIndex: number): number {
  const original = order[displayIndex];
  if (original === undefined) throw new RangeError(`no option at position ${displayIndex}`);
  return original;
}

/** The display position of an original option index. */
export function toDisplay(order: number[], originalIndex: number): number {
  return order.indexOf(originalIndex);
}
