/** Upload rules shared by the route handlers and the library UI (stage 15). */

export const MAX_FILE_BYTES = 25 * 1024 * 1024;
export const MAX_THUMB_BYTES = 200 * 1024;

export const UPLOAD_TYPES: Record<string, string> = {
  "application/pdf": "pdf",
  "image/jpeg": "jpg",
  "image/png": "png",
  "image/webp": "webp",
};

/** A thumbnail sits next to its file: <user>/<uuid>.thumb.webp. */
export function thumbPathFor(path: string): string {
  return path.replace(/\.[a-z]+$/, ".thumb.webp");
}

const PATH_RE = /^([0-9a-f-]{36})\/[0-9a-f-]{36}\.(pdf|jpg|png|webp)$/;

/** True when `path` is a file path under this user's own prefix. */
export function ownsPath(userId: string, path: string): boolean {
  const m = PATH_RE.exec(path);
  return m !== null && m[1] === userId;
}

/** "3.4 MB", "820 KB" */
export function formatBytes(n: number): string {
  if (n >= 1024 * 1024) return `${(n / (1024 * 1024)).toFixed(1)} MB`;
  return `${Math.max(1, Math.round(n / 1024))} KB`;
}
