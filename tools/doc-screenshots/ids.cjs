/** Test users and sessions shared by mock-supabase.cjs and shoot-app.cjs. */
const USERS = {
  student: { id: "11111111-1111-4111-8111-111111111111", email: "student@dev.test", handle: "STUD1", role: "student" },
  teacher: { id: "22222222-2222-4222-8222-222222222222", email: "teacher@dev.test", handle: "TEAC1", role: "teacher" },
  admin: { id: "33333333-3333-4333-8333-333333333333", email: "admin@dev.test", handle: "ADMN1", role: "admin" },
};
const S = { quiz: "5e55a000-0000-4000-8000-000000000001", exam: "5e55a000-0000-4000-8000-000000000002", done: "5e55a000-0000-4000-8000-000000000003" };
/** Session cookie for @supabase/ssr: an unsigned JWT the mock accepts (admins get aal2, as after a TOTP check). */
function sessionCookie(u) {
  const now = Math.floor(Date.now() / 1000), exp = now + 7 * 86400;
  const b64 = (o) => Buffer.from(JSON.stringify(o)).toString("base64url");
  const jwt = `${b64({ alg: "HS256", typ: "JWT" })}.${b64({ sub: u.id, aud: "authenticated", role: "authenticated", email: u.email, iat: now, exp,
    aal: u.role === "admin" ? "aal2" : "aal1", amr: [{ method: u.role === "admin" ? "totp" : "otp", timestamp: now }], session_id: "s-" + u.handle })}.sig`;
  const session = { access_token: jwt, token_type: "bearer", expires_in: 7 * 86400, expires_at: exp, refresh_token: "refresh",
    user: { id: u.id, aud: "authenticated", role: "authenticated", email: u.email, app_metadata: { provider: "email" }, user_metadata: {} } };
  return { name: "sb-localhost-auth-token", value: "base64-" + Buffer.from(JSON.stringify(session)).toString("base64url"), domain: "localhost", path: "/" };
}

/**
 * Keeps the screenshots free of surprise popups: the time-of-day badges count as earned, today's fun fact has
 * been shown, and (for game shots, `games: true`) the game badges are earned too. A few others are earned so the
 * badge case on Me shows both states.
 */
function quiet(ctx, { games = false } = {}) {
  const day = "2026-12-01T10:00:00.000Z";
  const ids = ["night_owl", "early_bird", "first_star", "explorer", "rainbow"]
    .concat(games ? ["game_master", "star_collector", "combo_5", "comeback", "fact_fan"] : []);
  const ach = { unlocked: Object.fromEntries(ids.map((id) => [id, day])), counts: { pokes: 12, facts: 4, stars: 17 },
    sets: { games: ["a", "b", "c", "d", "e"], met: ["kemi", "jelly", "fiz"], hues: ["0", "1", "2", "3", "4", "5"] } };
  return ctx.addInitScript((a) => {
    if (sessionStorage.getItem("quiet")) return;     // once per tab, so badges earned during a shot stay earned
    sessionStorage.setItem("quiet", "1");
    localStorage.setItem("ol-ach", a);
    localStorage.setItem("ol-fact-day", new Date().toDateString());
  }, JSON.stringify(ach));
}

module.exports = { USERS, S, sessionCookie, quiet };
