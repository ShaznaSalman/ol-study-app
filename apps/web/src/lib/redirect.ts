/**
 * Only same-site paths are allowed as post-login destinations, so a crafted link cannot send a
 * student to another website after signing in (open-redirect protection).
 */
export function safeNext(next: string | null | undefined): string {
  if (!next || !next.startsWith("/") || next.startsWith("//") || next.startsWith("/\\")) return "/";
  if (next.startsWith("/login") || next.startsWith("/auth/")) return "/";
  return next;
}
