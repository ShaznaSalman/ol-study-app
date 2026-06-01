import { NextResponse } from "next/server";
import { MAX_FILE_BYTES, MAX_THUMB_BYTES, UPLOAD_TYPES, ownsPath, thumbPathFor } from "@/lib/library/uploads";
import { getServerSupabase } from "@/lib/supabase/server";

/**
 * POST /api/uploads/sign  { size, mime }                 -> a signed upload URL for a new file
 *                         { size, mime: "image/webp", thumbFor: "<file path>" } -> for its thumbnail
 * Acts as the signed-in user: Storage policies still apply. Over quota: 413 { remaining }.
 */
export async function POST(request: Request) {
  const supabase = await getServerSupabase();
  const { data: auth } = await supabase.auth.getUser();
  const user = auth.user;
  if (!user) return NextResponse.json({ error: "not_signed_in" }, { status: 401 });

  const body = (await request.json().catch(() => null)) as { size?: unknown; mime?: unknown; thumbFor?: unknown } | null;
  const size = typeof body?.size === "number" && Number.isInteger(body.size) ? body.size : -1;
  const mime = typeof body?.mime === "string" ? body.mime : "";

  let path: string;
  if (typeof body?.thumbFor === "string") {
    if (!ownsPath(user.id, body.thumbFor) || mime !== "image/webp" || size < 1 || size > MAX_THUMB_BYTES) {
      return NextResponse.json({ error: "invalid_thumbnail" }, { status: 400 });
    }
    path = thumbPathFor(body.thumbFor);
  } else {
    const ext = UPLOAD_TYPES[mime];
    if (!ext) return NextResponse.json({ error: "invalid_type" }, { status: 415 });
    if (size < 1 || size > MAX_FILE_BYTES) return NextResponse.json({ error: "too_large", max: MAX_FILE_BYTES }, { status: 413 });
    const { data: usage, error } = await supabase.rpc("my_upload_usage");
    if (error || !usage) return NextResponse.json({ error: "try_again" }, { status: 503 });
    const remaining = Number((usage as { remaining: number }).remaining);
    if (size > remaining) return NextResponse.json({ error: "quota_exceeded", remaining }, { status: 413 });
    path = `${user.id}/${crypto.randomUUID()}.${ext}`;
  }

  const { data, error } = await supabase.storage.from("uploads").createSignedUploadUrl(path);
  if (error || !data) return NextResponse.json({ error: "try_again" }, { status: 503 });
  return NextResponse.json({ path, token: data.token, signedUrl: data.signedUrl });
}
