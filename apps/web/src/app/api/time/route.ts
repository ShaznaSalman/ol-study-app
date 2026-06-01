/**
 * Server time for the exam countdown (stage 10). The client measures its clock offset once from
 * this, so a phone with a wrong clock still gets exactly 60 minutes. Never cached.
 */
export const dynamic = "force-dynamic";

export function GET() {
  const now = Date.now();
  return Response.json({ now }, {
    headers: { "Cache-Control": "no-store", "X-Server-Time": String(now) },
  });
}
