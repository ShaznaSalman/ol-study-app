/**
 * Photo preparation before upload (stage 15): metadata (EXIF, including GPS location) is removed
 * at the byte level for JPEG, PNG and WebP, and photos over 2,000 px are scaled down on a canvas
 * (re-encoding also drops any metadata). Nothing leaves the phone with a location in it.
 */

const MAX_SIDE = 2000;

/** JPEG: drop APP1 (EXIF/XMP), APP13 (IPTC) and comment segments; keep everything else. */
function stripJpeg(b: Uint8Array): Uint8Array {
  if (b[0] !== 0xff || b[1] !== 0xd8) return b;
  const out: number[] = [0xff, 0xd8];
  let i = 2;
  while (i + 4 <= b.length) {
    if (b[i] !== 0xff) break;
    const marker = b[i + 1];
    if (marker === 0xda) {                       // start of scan: the rest is image data
      for (let k = i; k < b.length; k++) out.push(b[k]);
      return Uint8Array.from(out);
    }
    const len = (b[i + 2] << 8) | b[i + 3];
    const drop = marker === 0xe1 || marker === 0xed || marker === 0xfe;
    if (!drop) for (let k = i; k < i + 2 + len && k < b.length; k++) out.push(b[k]);
    i += 2 + len;
  }
  for (let k = i; k < b.length; k++) out.push(b[k]);
  return Uint8Array.from(out);
}

const PNG_SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const PNG_DROP = new Set(["eXIf", "tEXt", "zTXt", "iTXt", "tIME"]);

/** PNG: drop eXIf and text chunks. */
function stripPng(b: Uint8Array): Uint8Array {
  if (!PNG_SIG.every((v, k) => b[k] === v)) return b;
  const parts: Uint8Array[] = [b.subarray(0, 8)];
  let i = 8;
  while (i + 12 <= b.length) {
    const len = ((b[i] << 24) >>> 0) + (b[i + 1] << 16) + (b[i + 2] << 8) + b[i + 3];
    const type = String.fromCharCode(b[i + 4], b[i + 5], b[i + 6], b[i + 7]);
    const end = i + 12 + len;
    if (!PNG_DROP.has(type)) parts.push(b.subarray(i, end));
    i = end;
    if (type === "IEND") break;
  }
  return concat(parts);
}

/** WebP: drop EXIF and XMP chunks, clear their flags in VP8X, fix the RIFF size. */
function stripWebp(b: Uint8Array): Uint8Array {
  const tag = (o: number) => String.fromCharCode(b[o], b[o + 1], b[o + 2], b[o + 3]);
  if (tag(0) !== "RIFF" || tag(8) !== "WEBP") return b;
  const parts: Uint8Array[] = [];
  let i = 12;
  while (i + 8 <= b.length) {
    const len = b[i + 4] | (b[i + 5] << 8) | (b[i + 6] << 16) | (b[i + 7] << 24);
    const end = i + 8 + len + (len % 2);
    const type = tag(i);
    if (type !== "EXIF" && type !== "XMP ") {
      const chunk = b.slice(i, end);
      if (type === "VP8X") chunk[8] &= ~(0x08 | 0x04);       // EXIF and XMP flags
      parts.push(chunk);
    }
    i = end;
  }
  const body = concat(parts);
  const out = new Uint8Array(12 + body.length);
  out.set(b.subarray(0, 12));
  const size = 4 + body.length;
  out[4] = size & 0xff; out[5] = (size >> 8) & 0xff; out[6] = (size >> 16) & 0xff; out[7] = (size >> 24) & 0xff;
  out.set(body, 12);
  return out;
}

function concat(parts: Uint8Array[]): Uint8Array {
  const out = new Uint8Array(parts.reduce((s, p) => s + p.length, 0));
  let o = 0;
  for (const p of parts) { out.set(p, o); o += p.length; }
  return out;
}

/** Removes metadata (EXIF, GPS, text) from JPEG, PNG and WebP bytes; other bytes are returned unchanged. */
export function stripImageMetadata(bytes: Uint8Array, mime: string): Uint8Array {
  if (mime === "image/jpeg") return stripJpeg(bytes);
  if (mime === "image/png") return stripPng(bytes);
  if (mime === "image/webp") return stripWebp(bytes);
  return bytes;
}

/** Browser only: strip metadata, then scale photos over 2,000 px down (JPEG out for photos). */
export async function prepareImage(file: Blob, mime: string): Promise<{ blob: Blob; mime: string }> {
  const stripped = stripImageMetadata(new Uint8Array(await file.arrayBuffer()), mime);
  const blob = new Blob([stripped as Uint8Array<ArrayBuffer>], { type: mime });
  if (typeof createImageBitmap !== "function") return { blob, mime };
  const bitmap = await createImageBitmap(blob);
  const scale = Math.min(1, MAX_SIDE / Math.max(bitmap.width, bitmap.height));
  if (scale === 1) { bitmap.close(); return { blob, mime }; }
  const canvas = document.createElement("canvas");
  canvas.width = Math.round(bitmap.width * scale);
  canvas.height = Math.round(bitmap.height * scale);
  canvas.getContext("2d")!.drawImage(bitmap, 0, 0, canvas.width, canvas.height);
  bitmap.close();
  const outMime = mime === "image/png" ? "image/png" : "image/jpeg";
  const out = await new Promise<Blob>((res, rej) => canvas.toBlob((b) => (b ? res(b) : rej(new Error("encode"))), outMime, 0.85));
  return { blob: out, mime: outMime };
}

/** Browser only: a small WebP thumbnail (max 320 px) from an image or a rendered canvas. */
export async function thumbnailFrom(source: CanvasImageSource & { width: number; height: number }): Promise<Blob> {
  const scale = Math.min(1, 320 / Math.max(source.width, source.height));
  const canvas = document.createElement("canvas");
  canvas.width = Math.max(1, Math.round(source.width * scale));
  canvas.height = Math.max(1, Math.round(source.height * scale));
  canvas.getContext("2d")!.drawImage(source, 0, 0, canvas.width, canvas.height);
  return new Promise<Blob>((res, rej) => canvas.toBlob((b) => (b ? res(b) : rej(new Error("encode"))), "image/webp", 0.7));
}
