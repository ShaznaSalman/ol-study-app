import { beforeEach, describe, expect, it, vi } from "vitest";

const USER = "a1500000-0000-4000-8000-0000000000aa";
const state = { remaining: 1000, user: { id: USER } as { id: string } | null };
const signed = vi.fn(async (path: string) => ({ data: { token: "t", signedUrl: `https://s/${path}` }, error: null }));

vi.mock("@/lib/supabase/server", () => ({
  getServerSupabase: async () => ({
    auth: { getUser: async () => ({ data: { user: state.user } }) },
    rpc: async () => ({ data: { used: 0, quota: 100, remaining: state.remaining }, error: null }),
    storage: { from: () => ({ createSignedUploadUrl: signed }) },
  }),
}));

const { POST } = await import("./route");
const call = (body: unknown) => POST(new Request("http://x/api/uploads/sign", { method: "POST", body: JSON.stringify(body) }));

describe("POST /api/uploads/sign", () => {
  beforeEach(() => { state.remaining = 1000; state.user = { id: USER }; signed.mockClear(); });

  it("returns 413 with the remaining bytes when the file is 1 byte over the quota", async () => {
    const res = await call({ size: 1001, mime: "application/pdf" });
    expect(res.status).toBe(413);
    expect(await res.json()).toEqual({ error: "quota_exceeded", remaining: 1000 });
    expect(signed).not.toHaveBeenCalled();
  });
  it("signs an upload that fits, under the user's own prefix", async () => {
    const res = await call({ size: 1000, mime: "application/pdf" });
    expect(res.status).toBe(200);
    const body = await res.json();
    expect(body.path).toMatch(new RegExp(`^${USER}/[0-9a-f-]{36}\\.pdf$`));
  });
  it("refuses other types, oversized files, foreign thumbnails and signed-out users", async () => {
    expect((await call({ size: 10, mime: "application/x-msdownload" })).status).toBe(415);
    expect((await call({ size: 26 * 1024 * 1024, mime: "application/pdf" })).status).toBe(413);
    expect((await call({ size: 10, mime: "image/webp", thumbFor: "b0000000-0000-4000-8000-000000000000/x.pdf" })).status).toBe(400);
    state.user = null;
    expect((await call({ size: 10, mime: "application/pdf" })).status).toBe(401);
  });
});
