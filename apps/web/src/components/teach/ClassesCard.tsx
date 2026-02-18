"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import { Button } from "@/components/ui/Button";
import { useToast } from "@/components/ui/Toast";
import { useT } from "@/i18n/provider";
import { getBrowserSupabase } from "@/lib/supabase/client";

type Joined = { class_id: string; name: string; teacher: string };
type Preview = { class_id: string; name: string; teacher_handle: string; grade: string };
const KNOWN = ["invalid_code", "class_archived", "class_full", "too_many_classes"];

/** /me: classes joined, join with a code (confirmed with the class name and teacher handle), leave. */
export function ClassesCard({ joined }: { joined: Joined[] }) {
  const t = useT();
  const toast = useToast();
  const router = useRouter();
  const [code, setCode] = useState("");
  const [preview, setPreview] = useState<Preview | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const err = (msg: string | undefined) => t(`classes.errors_${KNOWN.includes(msg ?? "") ? msg : "generic"}`);

  async function check(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true); setError(null); setPreview(null);
    const { data, error: rpcError } = await getBrowserSupabase().rpc("class_preview", { p_code: code });
    setBusy(false);
    if (rpcError) setError(err(rpcError.message)); else setPreview(data as Preview);
  }
  async function join() {
    setBusy(true);
    const { error: rpcError } = await getBrowserSupabase().rpc("join_class", { p_code: code });
    setBusy(false);
    if (rpcError) { setError(err(rpcError.message)); return; }
    toast(t("classes.joined", { name: preview?.name ?? "" }), "success");
    setPreview(null); setCode("");
    router.refresh();
  }
  async function leave(c: Joined) {
    if (!window.confirm(t("classes.leaveConfirm", { name: c.name }))) return;
    await getBrowserSupabase().rpc("leave_class", { p_class_id: c.class_id });
    router.refresh();
  }

  return (
    <div className="flex flex-col gap-4">
      {joined.length === 0 ? <p className="text-muted">{t("classes.none")}</p> : (
        <ul className="flex flex-col gap-2">
          {joined.map((c) => (
            <li key={c.class_id} className="flex items-center justify-between gap-2">
              <span><span className="font-medium">{c.name}</span> <span className="text-sm text-muted">· {t("classes.teacherLine", { teacher: c.teacher })}</span></span>
              <Button variant="ghost" onClick={() => void leave(c)}>{t("classes.leave")}</Button>
            </li>
          ))}
        </ul>
      )}
      <form onSubmit={check} className="flex flex-wrap items-end gap-2">
        <label className="flex flex-col gap-1 font-medium">{t("classes.code")}
          <input value={code} onChange={(e) => setCode(e.target.value.toUpperCase().replace(/[^A-Z0-9]/g, "").slice(0, 6))}
            inputMode="text" autoCapitalize="characters" pattern="[A-Z0-9]{6}" required aria-describedby="class-error"
            className="min-h-11 w-32 rounded-xl border border-line bg-surface px-3 font-mono text-lg tracking-widest" /></label>
        <Button type="submit" variant="secondary" busy={busy && !preview}>{t("classes.check")}</Button>
      </form>
      <p id="class-error" role="alert" className="text-sm text-danger">{error ?? ""}</p>
      {preview ? (
        <div className="rounded-xl border-2 border-brand p-3" role="status">
          <p className="mb-2">{t("classes.confirm", { name: preview.name, grade: preview.grade, teacher: preview.teacher_handle })}</p>
          <div className="flex gap-2">
            <Button onClick={() => void join()} busy={busy}>{t("classes.yes")}</Button>
            <Button variant="ghost" onClick={() => setPreview(null)}>{t("library.cancel")}</Button>
          </div>
        </div>
      ) : null}
    </div>
  );
}
