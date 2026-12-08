import { decodeAvatar, drawAvatar, type AvatarParts } from "@/lib/avatar";

/**
 * A student's pixel avatar: their saved code, or the one picked from their handle. Plain SVG, so it works in
 * server and client components. Decorative unless given a label (the handle usually sits beside it). `zoom` shows
 * just the face, so small eye and mouth choices can be told apart.
 */
export function Avatar({ code, handle, parts, size = 40, label, zoom = false, className = "" }: {
  code?: string | null; handle?: string; parts?: AvatarParts; size?: number; label?: string; zoom?: boolean; className?: string;
}) {
  const runs = drawAvatar(parts ?? decodeAvatar(code, handle ?? ""));
  return (
    <svg viewBox={zoom ? "4 4 12 12" : "0 0 20 20"} width={size} height={size} shapeRendering="crispEdges"
      className={`shrink-0 border-2 border-frame bg-surface ${className}`}
      {...(label ? { role: "img", "aria-label": label } : { "aria-hidden": true })}>
      {runs.map(([x, y, w, c]) => <rect key={`${x}-${y}`} x={x} y={y} width={w} height={1} fill={c} />)}
    </svg>
  );
}
