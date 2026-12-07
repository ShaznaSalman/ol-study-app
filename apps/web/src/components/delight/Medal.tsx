/** A pixel medal: a ribbon and a round disc with the badge's emoji. Locked medals are grey, earned ones shine. */
export function Medal({ emoji, color, earned, size = 56, fresh = false }: {
  emoji: string; color: string; earned: boolean; size?: number; fresh?: boolean;
}) {
  return (
    <span aria-hidden="true" className={`medal ${earned ? "medal-earned" : "medal-locked"} ${fresh ? "medal-new" : ""}`}>
      <span className="medal-ribbon">
        <span style={{ background: color }} />
        <span style={{ background: "#f4f1e8" }} />
        <span style={{ background: color }} />
      </span>
      <span className="medal-disc" style={{ width: size, height: size, background: color, marginTop: -2 }}>
        <span style={{ fontSize: size * 0.48, lineHeight: 1 }}>{emoji}</span>
      </span>
      {!earned ? <span className="absolute right-0 bottom-0 text-sm">🔒</span> : null}
    </span>
  );
}
