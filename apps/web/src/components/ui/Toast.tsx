"use client";

import { createContext, useCallback, useContext, useEffect, useRef, useState } from "react";

type Tone = "info" | "success" | "error";
type ToastItem = { id: number; text: string; tone: Tone };
type Show = (text: string, tone?: Tone) => void;

const ToastContext = createContext<Show>(() => {});

/** Short messages announced to screen readers (polite for info/success, assertive for errors). */
export function ToastProvider({ children, timeoutMs = 4000 }: { children: React.ReactNode; timeoutMs?: number }) {
  const [items, setItems] = useState<ToastItem[]>([]);
  const next = useRef(1);
  const show = useCallback<Show>((text, tone = "info") => {
    const id = next.current++;
    setItems((xs) => [...xs, { id, text, tone }]);
    window.setTimeout(() => setItems((xs) => xs.filter((x) => x.id !== id)), timeoutMs);
  }, [timeoutMs]);

  return (
    <ToastContext.Provider value={show}>
      {children}
      <div className="pointer-events-none fixed inset-x-0 bottom-20 z-50 lg:bottom-6 lg:left-[17rem] flex flex-col items-center gap-2 px-4">
        <div aria-live="polite" className="contents">
          {items.filter((i) => i.tone !== "error").map((i) => <ToastView key={i.id} item={i} />)}
        </div>
        <div aria-live="assertive" className="contents">
          {items.filter((i) => i.tone === "error").map((i) => <ToastView key={i.id} item={i} />)}
        </div>
      </div>
    </ToastContext.Provider>
  );
}

function ToastView({ item }: { item: ToastItem }) {
  const [shown, setShown] = useState(false);
  useEffect(() => setShown(true), []);
  const tone = item.tone === "error" ? "bg-danger text-white" : item.tone === "success" ? "bg-success text-white" : "bg-ink text-surface";
  return (
    <p role="status" className={`pointer-events-auto max-w-md rounded-xl px-4 py-3 text-base shadow-lg transition-opacity ${tone} ${shown ? "opacity-100" : "opacity-0"}`}>
      {item.text}
    </p>
  );
}

export function useToast(): Show {
  return useContext(ToastContext);
}
