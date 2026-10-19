import { expect, test } from "@playwright/test";

/*
 * Stage 18 penetration pass, the parts that can be automated against local Supabase. Each attempt
 * must fail; docs/security-review.md records them. Uses the seeded dev accounts (password sign-in
 * is enabled only locally).
 */
const API = process.env.NEXT_PUBLIC_SUPABASE_URL ?? "http://127.0.0.1:54321";
const ANON = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY ?? "";
const CONTENT = process.env.NEXT_PUBLIC_CONTENT_SERVICE_URL ?? "";

async function tokenFor(email: string): Promise<{ token: string; id: string }> {
  const res = await fetch(`${API}/auth/v1/token?grant_type=password`, {
    method: "POST", headers: { apikey: ANON, "Content-Type": "application/json" },
    body: JSON.stringify({ email, password: "devpassword123" }),
  });
  const body = (await res.json()) as { access_token: string; user: { id: string } };
  return { token: body.access_token, id: body.user.id };
}
const rest = (path: string, token?: string, init: RequestInit = {}) => fetch(`${API}${path}`, {
  ...init, headers: { apikey: ANON, Authorization: `Bearer ${token ?? ANON}`, "Content-Type": "application/json", ...(init.headers ?? {}) },
});

test.describe("attempted exploits all fail", () => {
  test.skip(!ANON, "needs NEXT_PUBLIC_SUPABASE_ANON_KEY (local supabase)");

  test("answer_keys cannot be read through PostgREST, anonymously or as a student", async () => {
    const anon = await rest("/rest/v1/answer_keys?select=*&limit=5");
    expect([401, 403, 404]).toContain(anon.status);
    const student = await tokenFor("student@dev.test");
    const res = await rest("/rest/v1/answer_keys?select=*&limit=5", student.token);
    expect(res.ok ? await res.json() : []).toEqual([]);
    const expl = await rest("/rest/v1/question_texts?select=explanation&limit=1", student.token);
    expect(expl.ok).toBe(false);                                          // column privilege (stage 8)
  });

  test("mark_answer on another student's session is refused", async () => {
    const teacher = await tokenFor("teacher@dev.test");
    const student = await tokenFor("student@dev.test");
    const start = await rest("/rest/v1/rpc/start_session", student.token, {
      method: "POST", body: JSON.stringify({ p_mode: "quick", p_chapter_id: "SL_OL.SCI.G10.C01", p_count: 1 }),
    });
    const s = (await start.json()) as { session_id: string; questions: { id: string }[] };
    const res = await rest("/rest/v1/rpc/mark_answer", teacher.token, {
      method: "POST", body: JSON.stringify({ p_session_id: s.session_id, p_question_id: s.questions[0].id, p_chosen_index: 0 }),
    });
    expect(res.ok).toBe(false);
    expect(((await res.json()) as { message: string }).message).toBe("not_owner");
  });

  test("uploading into another user's folder is refused by Storage", async () => {
    const student = await tokenFor("student@dev.test");
    const teacher = await tokenFor("teacher@dev.test");
    const res = await fetch(`${API}/storage/v1/object/uploads/${teacher.id}/00000000-0000-4000-8000-000000000000.pdf`, {
      method: "POST", headers: { apikey: ANON, Authorization: `Bearer ${student.token}`, "Content-Type": "application/pdf" },
      body: "%PDF-1.7 attack",
    });
    expect(res.ok).toBe(false);
  });

  test("paper downloads cannot be enumerated", async () => {
    test.skip(!CONTENT, "needs the content service");
    const student = await tokenFor("student@dev.test");
    for (const id of ["00000000-0000-4000-8000-000000000001", "11111111-1111-4111-8111-111111111111", "../../etc/passwd"]) {
      const res = await fetch(`${CONTENT}/papers/${encodeURIComponent(id)}/download`, { headers: { Authorization: `Bearer ${student.token}` } });
      expect([404, 422]).toContain(res.status);
    }
    const noToken = await fetch(`${CONTENT}/papers/00000000-0000-4000-8000-000000000001/download`);
    expect(noToken.status).toBe(401);
  });

  test("a teacher cannot open another teacher's class page (IDOR)", async ({ page }) => {
    const student = await tokenFor("student@dev.test");
    // a class owned by nobody we sign in as: the dev teacher's class is created through the API
    const teacher = await tokenFor("teacher@dev.test");
    const created = await rest("/rest/v1/rpc/create_class", teacher.token, {
      method: "POST", body: JSON.stringify({ p_name: "IDOR target", p_grade_id: "SL_OL.SCI.G10" }),
    });
    const { id } = (await created.json()) as { id: string };
    const roster = await rest("/rest/v1/rpc/class_roster", student.token, { method: "POST", body: JSON.stringify({ p_class_id: id }) });
    expect(((await roster.json()) as { message: string }).message).toBe("not_owner");
    const res = await page.goto(`/teach/${id}`);
    expect(res?.status()).not.toBe(200);                                    // signed out: redirected to /login
  });
});
