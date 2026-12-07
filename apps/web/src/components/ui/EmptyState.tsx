import { Buddy } from "@/components/mascot/Buddy";

/** An empty page. With `buddy` (a place name), a buddy stands in for the icon and says `say`. */
export function EmptyState({ title, body, action, icon = "📘", buddy, say }: {
  title: string;
  body?: string;
  action?: React.ReactNode;
  icon?: string;
  buddy?: string;
  say?: string;
}) {
  return (
    <div className="flex flex-col items-center gap-3 rounded-2xl border border-dashed border-line px-6 py-10 text-center">
      {buddy ? <Buddy place={buddy} say={say} scale={0.55} className="text-left" /> : <span aria-hidden="true" className="text-4xl">{icon}</span>}
      <h2 className="text-lg font-semibold">{title}</h2>
      {body ? <p className="max-w-sm text-base text-muted">{body}</p> : null}
      {action}
    </div>
  );
}
