"use client";

import { useRouter } from "next/navigation";
import { useEffect, useRef, useState } from "react";
import { Confetti } from "@/components/delight/Confetti";
import { Button } from "@/components/ui/Button";
import { useToast } from "@/components/ui/Toast";
import { useT } from "@/i18n/provider";
import { ACH_EVENT, unlock, unlockedBadges } from "@/lib/achievements";
import {
  AVATAR_OPTIONS, BG, HAIR, OUTFIT, SKIN, decodeAvatar, encodeAvatar, lockFor, randomAvatar, type AvatarParts, type Slot,
} from "@/lib/avatar";
import { errorCode } from "@/lib/errors";
import { motionReduced } from "@/lib/look";
import { play } from "@/lib/sfx";
import { getBrowserSupabase } from "@/lib/supabase/client";
import { Avatar } from "./Avatar";

/** Colour slots show swatches; the others show the avatar wearing each option (face parts close up). */
const SWATCHES: Partial<Record<Slot, string[]>> = {
  skin: SKIN.map(([c]) => c), hairColor: HAIR.map(([c]) => c), outfitColor: OUTFIT, bg: BG,
};

const TABS: { id: string; slots: Slot[] }[] = [
  { id: "face", slots: ["skin", "eyes", "mouth"] },
  { id: "hair", slots: ["hair", "hairColor"] },
  { id: "clothes", slots: ["outfit", "outfitColor"] },
  { id: "extras", slots: ["accessory", "bg", "frame"] },
];

/** One part: a row of radio chips. Parts earned with a badge stay locked until the badge is. */
function PartPicker({ slot, parts, earned, onPick }: {
  slot: Slot; parts: AvatarParts; earned: Record<string, string>; onPick: (slot: Slot, i: number) => void;
}) {
  const t = useT();
  const swatch = SWATCHES[slot];
  return (
    <fieldset className="flex flex-col gap-1.5">
      <legend className="mb-1 text-base font-semibold">{t(`avatar.slots.${slot}`)}</legend>
      <div className="flex flex-wrap gap-2">
        {AVATAR_OPTIONS[slot].map((name, i) => {
          const lock = lockFor(slot, i);
          const locked = !!lock && !earned[lock];
          const label = t(`avatar.${slot}.${name}`);
          return (
            <label key={name} title={locked ? t("avatar.lockedHint", { badge: t(`achievements.${lock}`) }) : label}
              className={`relative flex cursor-pointer flex-col items-center gap-1 border-2 p-1.5 text-xs
                ${locked ? "cursor-not-allowed border-dashed border-line opacity-60" : "border-line bg-surface hover:bg-surface-muted"}
                has-[:checked]:border-frame has-[:checked]:bg-surface-muted has-[:checked]:shadow-[3px_3px_0_var(--c-shadow)]
                has-[:focus-visible]:outline has-[:focus-visible]:outline-2 has-[:focus-visible]:outline-brand`}>
              <input type="radio" name={`avatar-${slot}`} value={i} checked={parts[slot] === i} disabled={locked}
                onChange={() => onPick(slot, i)} className="sr-only"
                aria-label={locked ? `${label} (${t("avatar.locked")})` : label} />
              {swatch
                ? <span aria-hidden="true" className="block size-9 border-2 border-frame" style={{ background: swatch[i] }} />
                : <Avatar parts={{ ...parts, [slot]: i }} size={48} zoom={slot === "eyes" || slot === "mouth"} className="border" />}
              <span aria-hidden="true" className="max-w-16 truncate">{locked ? "🔒 " : ""}{swatch ? "" : label}</span>
            </label>
          );
        })}
      </div>
    </fieldset>
  );
}

/**
 * Me > My avatar: build a pixel avatar from parts, see it big, roll a random one, and save it to the profile
 * (shown beside the handle on Home, in the menu and on the leaderboard).
 */
export function AvatarEditor({ userId, handle, code }: { userId: string; handle: string; code: string | null }) {
  const t = useT();
  const toast = useToast();
  const router = useRouter();
  const [saved, setSaved] = useState(() => encodeAvatar(decodeAvatar(code, handle)));
  const [parts, setParts] = useState<AvatarParts>(() => decodeAvatar(code, handle));
  const [tab, setTab] = useState(TABS[0].id);
  const [earned, setEarned] = useState<Record<string, string>>({});
  const [busy, setBusy] = useState(false);
  /** The preview's little show: a hop after each pick, a spin and confetti on save. */
  const [show, setShow] = useState({ n: 0, kind: "" });
  const [party, setParty] = useState(0);
  const [rolling, setRolling] = useState(false);
  const rollTimer = useRef(0);
  useEffect(() => () => window.clearInterval(rollTimer.current), []);
  const perform = (kind: string) => setShow((s) => ({ n: s.n + 1, kind }));

  useEffect(() => {
    const load = () => setEarned(unlockedBadges());
    load();
    window.addEventListener(ACH_EVENT, load);
    return () => window.removeEventListener(ACH_EVENT, load);
  }, []);

  const current = encodeAvatar(parts);
  const changed = current !== saved || !code;
  const pick = (slot: Slot, i: number) => { setParts((p) => ({ ...p, [slot]: i })); play("pop"); perform("toy-hop"); };

  /** Surprise me: a slot-machine shuffle through a few random looks, slowing down, then landing on one. */
  function roll() {
    const final = randomAvatar(earned);
    if (motionReduced()) { setParts(final); play("bubble"); return; }
    setRolling(true);
    let n = 0;
    window.clearInterval(rollTimer.current);
    rollTimer.current = window.setInterval(() => {
      n++;
      if (n < 9) { setParts(randomAvatar(earned)); play("tick", false, 1 + n * 0.05); return; }
      window.clearInterval(rollTimer.current);
      setParts(final);
      setRolling(false);
      play("coin");
      perform("toy-hop");
    }, 80);
  }

  async function save() {
    setBusy(true);
    const { error } = await getBrowserSupabase().from("profiles").update({ avatar: current }).eq("user_id", userId);
    setBusy(false);
    if (error) { toast(t(`errors.${errorCode(error)}`), "error"); return; }
    setSaved(current);
    play("sparkle");
    perform("toy-spin");
    setParty(Date.now());
    toast(t("avatar.saved"), "success");
    unlock("fresh_look");
    router.refresh();
  }

  const active = TABS.find((x) => x.id === tab) ?? TABS[0];
  return (
    <div className="grid gap-5 md:grid-cols-[13rem_minmax(0,1fr)]" data-testid="avatar-editor">
      <div className="flex flex-col items-center gap-3 md:sticky md:top-4 md:self-start">
        <span key={show.n} className={`toy-body ${show.kind}`}>
          <Avatar parts={parts} size={176} label={t("avatar.preview", { handle })} className="border-4 shadow-[6px_6px_0_var(--c-shadow)]" />
        </span>
        <Confetti run={party} />
        <p className="font-mono text-lg tracking-wider">{handle}</p>
        <Button variant="secondary" block disabled={rolling} onClick={roll}>
          <span aria-hidden="true">🎲</span> {t("avatar.random")}
        </Button>
        <Button variant="secondary" block disabled={rolling || current === saved}
          onClick={() => { setParts(decodeAvatar(saved, handle)); play("whoosh"); perform("toy-hop"); }}>
          <span aria-hidden="true">↺</span> {t("avatar.undo")}
        </Button>
        <Button block busy={busy} disabled={rolling || !changed} onClick={save}>
          <span aria-hidden="true">💾</span> {t("avatar.save")}
        </Button>
        {!code ? <p className="text-center text-sm text-muted">{t("avatar.fromHandle")}</p> : null}
      </div>
      <div className="flex min-w-0 flex-col gap-4">
        <div role="tablist" aria-label={t("avatar.title")} className="flex flex-wrap gap-2">
          {TABS.map((x) => (
            <button key={x.id} type="button" role="tab" id={`avatar-tab-${x.id}`} aria-selected={tab === x.id}
              aria-controls="avatar-panel" onClick={() => setTab(x.id)}
              className={`pixel-btn min-h-11 px-4 ${tab === x.id ? "bg-brand text-white" : "bg-surface text-ink hover:bg-surface-muted"}`}>
              {t(`avatar.tabs.${x.id}`)}
            </button>
          ))}
        </div>
        <div role="tabpanel" id="avatar-panel" aria-labelledby={`avatar-tab-${active.id}`} className="flex flex-col gap-5">
          {active.slots.map((s) => <PartPicker key={s} slot={s} parts={parts} earned={earned} onPick={pick} />)}
          {active.id === "extras" ? <p className="text-sm text-muted">{t("avatar.locksHint")}</p> : null}
        </div>
      </div>
    </div>
  );
}
