"use client";

import { useEffect, useState } from "react";
import { Button } from "@/components/ui/Button";
import { Field } from "@/components/ui/Field";
import { useT } from "@/i18n/provider";
import { errorCode } from "@/lib/errors";
import { getBrowserSupabase } from "@/lib/supabase/client";
import { safeNext } from "@/lib/redirect";

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

export function LoginForm({ next }: { next?: string }) {
  const t = useT();
  const [email, setEmail] = useState("");
  const [state, setState] = useState<"idle" | "sending" | "sent">("idle");
  const [error, setError] = useState<string | null>(null);
  const [signupsOpen, setSignupsOpen] = useState(true);
  useEffect(() => {
    void getBrowserSupabase().rpc("signups_open").then(({ data }) => { if (data === false) setSignupsOpen(false); });
  }, []);
  const callback = () => `${window.location.origin}/auth/callback?next=${encodeURIComponent(safeNext(next))}`;

  async function sendLink(e: React.FormEvent) {
    e.preventDefault();
    if (!EMAIL_RE.test(email.trim())) { setError(t("login.invalidEmail")); return; }
    setError(null);
    setState("sending");
    const { error: err } = await getBrowserSupabase().auth.signInWithOtp({
      email: email.trim(),
      // while sign-ups are paused, existing accounts can still sign in (the database refuses new ones too)
      options: { emailRedirectTo: callback(), shouldCreateUser: signupsOpen },
    });
    if (err) { setState("idle"); setError(t(`errors.${errorCode(err)}`)); return; }
    setState("sent");
  }

  async function google() {
    setError(null);
    const { error: err } = await getBrowserSupabase().auth.signInWithOAuth({ provider: "google", options: { redirectTo: callback() } });
    if (err) setError(t(`errors.${errorCode(err)}`));
  }

  if (state === "sent") {
    return <p role="status" className="rounded-2xl border border-line bg-surface p-4 text-base">{t("login.sent")}</p>;
  }
  return (
    <div className="flex flex-col gap-5">
      {!signupsOpen ? <p role="status" className="rounded-xl bg-surface-muted p-3 text-base">{t("login.signupsPaused")}</p> : null}
      <form onSubmit={sendLink} noValidate className="flex flex-col gap-4">
        <Field label={t("login.email")} hint={t("login.emailHint")} type="email" inputMode="email" autoComplete="email"
          name="email" value={email} onChange={(e) => setEmail(e.target.value)} error={error} required />
        <Button type="submit" block busy={state === "sending"}>
          {state === "sending" ? t("login.sending") : t("login.send")}
        </Button>
      </form>
      <div className="flex items-center gap-3 text-sm text-muted" aria-hidden="true">
        <span className="h-px flex-1 bg-line" />{t("login.or")}<span className="h-px flex-1 bg-line" />
      </div>
      <Button variant="secondary" block onClick={google}>{t("login.google")}</Button>
    </div>
  );
}
