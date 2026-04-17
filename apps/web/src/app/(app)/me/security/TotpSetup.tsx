"use client";

import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { Button } from "@/components/ui/Button";
import { useT } from "@/i18n/provider";
import { getBrowserSupabase } from "@/lib/supabase/client";

/** TOTP two-step sign-in (Supabase MFA): enrol once, then verify to reach aal2 for admin pages. */
export function TotpSetup({ next }: { next: string }) {
  const t = useT();
  const router = useRouter();
  const [factorId, setFactorId] = useState<string | null>(null);
  const [qr, setQr] = useState<string | null>(null);
  const [secret, setSecret] = useState<string | null>(null);
  const [code, setCode] = useState("");
  const [error, setError] = useState(false);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    void getBrowserSupabase().auth.mfa.listFactors().then(({ data }) => {
      const verified = data?.totp.find((f) => f.status === "verified");
      if (verified) setFactorId(verified.id);
    });
  }, []);

  async function enrol() {
    setBusy(true);
    const { data, error: e } = await getBrowserSupabase().auth.mfa.enroll({ factorType: "totp" });
    setBusy(false);
    if (e || !data) { setError(true); return; }
    setFactorId(data.id); setQr(data.totp.qr_code); setSecret(data.totp.secret);
  }

  async function verify(ev: React.FormEvent) {
    ev.preventDefault();
    if (!factorId) return;
    setBusy(true); setError(false);
    const { error: e } = await getBrowserSupabase().auth.mfa.challengeAndVerify({ factorId, code });
    setBusy(false);
    if (e) { setError(true); return; }
    router.replace(next.startsWith("/") && !next.startsWith("//") ? next : "/me");
    router.refresh();
  }

  return (
    <div className="flex flex-col gap-4">
      {!factorId ? <Button onClick={() => void enrol()} busy={busy} className="self-start">{t("security.start")}</Button> : null}
      {qr ? (
        <>
          <p>{t("security.scan")}</p>
          {/* eslint-disable-next-line @next/next/no-img-element -- QR code data URL from Supabase */}
          <img src={qr} alt="" width={200} height={200} className="rounded-xl bg-white p-2" />
          <p className="break-all font-mono text-sm">{t("security.secret", { secret: secret ?? "" })}</p>
        </>
      ) : factorId ? <p>{t("security.verifyNow")}</p> : null}
      {factorId ? (
        <form onSubmit={verify} className="flex flex-wrap items-end gap-2">
          <label className="flex flex-col gap-1 font-medium">{t("security.code")}
            <input value={code} onChange={(e) => setCode(e.target.value.replace(/\D/g, "").slice(0, 6))} inputMode="numeric"
              autoComplete="one-time-code" required pattern="\d{6}" className="min-h-11 w-32 rounded-xl border border-line bg-surface px-3 font-mono text-lg tracking-widest" />
          </label>
          <Button type="submit" busy={busy}>{t("security.verify")}</Button>
        </form>
      ) : null}
      {error ? <p role="alert" className="text-danger">{t("security.wrong")}</p> : null}
    </div>
  );
}
