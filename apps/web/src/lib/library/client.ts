"use client";

import { getBrowserSupabase } from "@/lib/supabase/client";
import { prepareImage, thumbnailFrom } from "./image";
import { MAX_FILE_BYTES, UPLOAD_TYPES } from "./uploads";

type UploadError = { error: "too_large" | "quota_exceeded" | "invalid_type" | "failed"; remaining?: number };

/** pdf.js, loaded only in the browser when needed; the worker is a separate file. */
export async function loadPdfjs() {
  const pdfjs = await import("pdfjs-dist");
  pdfjs.GlobalWorkerOptions.workerSrc = new URL("pdfjs-dist/build/pdf.worker.min.mjs", import.meta.url).toString();
  return pdfjs;
}

async function makeThumbnail(blob: Blob, mime: string): Promise<Blob | null> {
  try {
    if (mime === "application/pdf") {
      const pdfjs = await loadPdfjs();
      const doc = await pdfjs.getDocument({ data: new Uint8Array(await blob.arrayBuffer()) }).promise;
      const page = await doc.getPage(1);
      const viewport = page.getViewport({ scale: 320 / page.getViewport({ scale: 1 }).width });
      const canvas = document.createElement("canvas");
      canvas.width = Math.ceil(viewport.width);
      canvas.height = Math.ceil(viewport.height);
      await page.render({ canvasContext: canvas.getContext("2d")!, viewport }).promise;
      await doc.destroy();
      return await thumbnailFrom(canvas);
    }
    const bitmap = await createImageBitmap(blob);
    const thumb = await thumbnailFrom(bitmap);
    bitmap.close();
    return thumb;
  } catch {
    return null;                                    // no thumbnail is fine; the file still uploads
  }
}

async function signAndPut(body: object, blob: Blob): Promise<{ path: string } | UploadError> {
  const res = await fetch("/api/uploads/sign", { method: "POST", body: JSON.stringify(body), headers: { "Content-Type": "application/json" } });
  const data = (await res.json().catch(() => ({}))) as { path?: string; token?: string; error?: string; remaining?: number };
  if (!res.ok || !data.path || !data.token) {
    const e = data.error === "quota_exceeded" || data.error === "too_large" || data.error === "invalid_type" ? data.error : "failed";
    return { error: e, remaining: data.remaining };
  }
  const { error } = await getBrowserSupabase().storage.from("uploads").uploadToSignedUrl(data.path, data.token, blob, {
    contentType: (body as { mime: string }).mime,
  });
  return error ? { error: "failed" } : { path: data.path };
}

/**
 * Uploads one file straight to Storage: photos lose their metadata and are scaled to 2,000 px,
 * a thumbnail is made on the device, then the row is recorded with the user's own session.
 */
export async function uploadToLibrary(file: Blob, title: string, subjectId: string | null): Promise<{ id: string } | UploadError> {
  let mime = file.type;
  if (!UPLOAD_TYPES[mime]) return { error: "invalid_type" };
  let blob: Blob = file;
  if (mime.startsWith("image/")) ({ blob, mime } = await prepareImage(file, mime));
  if (blob.size > MAX_FILE_BYTES) return { error: "too_large" };

  const put = await signAndPut({ size: blob.size, mime }, blob);
  if ("error" in put) return put;
  const thumb = await makeThumbnail(blob, mime);
  let hasThumb = false;
  if (thumb) hasThumb = !("error" in (await signAndPut({ size: thumb.size, mime: "image/webp", thumbFor: put.path }, thumb)));

  const res = await fetch("/api/uploads/complete", {
    method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ path: put.path, title, subjectId, size: blob.size, mime, hasThumb }),
  });
  const data = (await res.json().catch(() => ({}))) as { id?: string; error?: string; remaining?: number };
  if (res.status === 413) return { error: "quota_exceeded", remaining: data.remaining };
  return res.ok && data.id ? { id: data.id } : { error: "failed" };
}

/** Photos of pages -> one PDF (pdf-lib), each page sized to its photo, metadata already stripped. */
export async function photosToPdf(photos: Blob[]): Promise<Blob> {
  const { PDFDocument } = await import("pdf-lib");
  const doc = await PDFDocument.create();
  for (const photo of photos) {
    const { blob, mime } = await prepareImage(photo, photo.type === "image/png" ? "image/png" : "image/jpeg");
    const bytes = new Uint8Array(await blob.arrayBuffer());
    const img = mime === "image/png" ? await doc.embedPng(bytes) : await doc.embedJpg(bytes);
    const page = doc.addPage([img.width, img.height]);
    page.drawImage(img, { x: 0, y: 0, width: img.width, height: img.height });
  }
  doc.setProducer("OL Study App");
  doc.setCreator("OL Study App");
  return new Blob([(await doc.save()) as Uint8Array<ArrayBuffer>], { type: "application/pdf" });
}
