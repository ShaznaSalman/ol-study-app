import { NextResponse } from "next/server";
import { UPLOAD_TYPES, ownsPath, thumbPathFor } from "@/lib/library/uploads";
import { getServerSupabase } from "@/lib/supabase/server";

const SUBJECT_RE = /^[A-Z_]+\.[A-Z]+$/;

/**
 * POST /api/uploads/complete { path, title, subjectId?, size, mime, hasThumb? }
 * Records the uploaded file with the user's own session (RLS and the uploads_guard trigger apply:
 * own prefix, allowed type, quota). The content service then checks the file's bytes.
 */
export async function POST(request: Request) {
  const supabase = await getServerSupabase();
  const { data: auth } = await supabase.auth.getUser();
  const user = auth.user;
  if (!user) return NextResponse.json({ error: "not_signed_in" }, { status: 401 });

  const b = (await request.json().catch(() => null)) as Record<string, unknown> | null;
  const path = typeof b?.path === "string" ? b.path : "";
  const title = typeof b?.title === "string" ? b.title.trim().slice(0, 200) : "";
  const subjectId = typeof b?.subjectId === "string" && SUBJECT_RE.test(b.subjectId) ? b.subjectId : null;
  const size = typeof b?.size === "number" ? b.size : 0;
  const mime = typeof b?.mime === "string" ? b.mime : "";
  if (!ownsPath(user.id, path) || !title || !UPLOAD_TYPES[mime] || size < 1) {
    return NextResponse.json({ error: "invalid_upload" }, { status: 400 });
  }

  const { data, error } = await supabase.from("uploads").insert({
    user_id: user.id, title, subject_id: subjectId, storage_path: path, size_bytes: size, mime_type: mime,
    thumb_path: b?.hasThumb === true ? thumbPathFor(path) : null,
  }).select("id, status").single();
  if (error) {
    if (error.message === "quota_exceeded") {
      const remaining = Number(/remaining=(\d+)/.exec(error.details ?? "")?.[1] ?? 0);
      await supabase.storage.from("uploads").remove([path, thumbPathFor(path)]);
      return NextResponse.json({ error: "quota_exceeded", remaining }, { status: 413 });
    }
    return NextResponse.json({ error: "invalid_upload" }, { status: 400 });
  }
  return NextResponse.json(data, { status: 201 });
}
