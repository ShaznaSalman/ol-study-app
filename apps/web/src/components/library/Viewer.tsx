"use client";

import { useEffect, useRef, useState } from "react";
import { Button } from "@/components/ui/Button";
import { useT } from "@/i18n/provider";
import { getCachedFile, putCachedFile } from "@/lib/library/cache";
import { loadPdfjs } from "@/lib/library/client";
import { getBrowserSupabase } from "@/lib/supabase/client";

type Pdf = Awaited<ReturnType<Awaited<ReturnType<typeof loadPdfjs>>["getDocument"]>["promise"]>;

/** Gets the file: online -> one-hour signed URL, then kept on this device; offline -> the kept copy. */
async function loadFile(id: string, path: string): Promise<{ blob: Blob; offline: boolean } | null> {
  if (typeof navigator !== "undefined" && navigator.onLine) {
    try {
      const { data } = await getBrowserSupabase().storage.from("uploads").createSignedUrl(path, 3600);
      if (data?.signedUrl) {
        const res = await fetch(data.signedUrl);
        if (res.ok) {
          const blob = await res.blob();
          await putCachedFile(id, blob);
          return { blob, offline: false };
        }
      }
    } catch { /* fall back to the device copy */ }
  }
  const cached = await getCachedFile(id);
  return cached ? { blob: cached, offline: true } : null;
}

function PdfPage({ pdf, n, width, id }: { pdf: Pdf; n: number; width: number; id?: string }) {
  const ref = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    let task: { cancel: () => void } | null = null;
    void pdf.getPage(n).then((page) => {
      const canvas = ref.current;
      if (!canvas) return;
      const ratio = window.devicePixelRatio || 1;
      const viewport = page.getViewport({ scale: (width / page.getViewport({ scale: 1 }).width) * ratio });
      canvas.width = Math.ceil(viewport.width);
      canvas.height = Math.ceil(viewport.height);
      canvas.style.width = `${width}px`;
      const r = page.render({ canvasContext: canvas.getContext("2d")!, viewport });
      task = r;
      void r.promise.catch(() => {});
    });
    return () => task?.cancel();
  }, [pdf, n, width]);
  return <canvas ref={ref} id={id} className="h-auto max-w-full rounded border border-line bg-white" />;
}

export function Viewer({ id, path, mime, title }: { id: string; path: string; mime: string; title: string }) {
  const t = useT();
  const [state, setState] = useState<"loading" | "ready" | "missing">("loading");
  const [offline, setOffline] = useState(false);
  const [url, setUrl] = useState<string | null>(null);
  const [pdf, setPdf] = useState<Pdf | null>(null);
  const [zoom, setZoom] = useState(1);
  const [width, setWidth] = useState(360);
  const box = useRef<HTMLDivElement>(null);

  useEffect(() => {
    let objectUrl: string | null = null;
    let doc: Pdf | null = null;
    void (async () => {
      const got = await loadFile(id, path);
      if (!got) { setState("missing"); return; }
      setOffline(got.offline);
      if (mime === "application/pdf") {
        const pdfjs = await loadPdfjs();
        doc = await pdfjs.getDocument({ data: new Uint8Array(await got.blob.arrayBuffer()) }).promise;
        setPdf(doc);
      } else {
        objectUrl = URL.createObjectURL(got.blob);
        setUrl(objectUrl);
      }
      setState("ready");
    })();
    return () => { if (objectUrl) URL.revokeObjectURL(objectUrl); void doc?.destroy(); };
  }, [id, path, mime]);

  useEffect(() => {
    const measure = () => setWidth(Math.max(240, (box.current?.clientWidth ?? 360) - 8));
    measure();
    window.addEventListener("resize", measure);
    return () => window.removeEventListener("resize", measure);
  }, []);

  if (state === "loading") return <p role="status" className="text-base">{t("library.loading")}</p>;
  if (state === "missing") return <p role="alert" className="text-base">{t("library.notOffline")}</p>;

  return (
    <div className="flex flex-col gap-3" ref={box} data-testid="viewer">
      {offline ? <p className="text-sm text-muted">{t("library.offlineCopy")}</p> : null}
      <div className="flex gap-2">
        <Button variant="secondary" onClick={() => setZoom((z) => Math.max(0.5, z - 0.25))} aria-label={t("library.zoomOut")}>−</Button>
        <Button variant="secondary" onClick={() => setZoom((z) => Math.min(4, z + 0.25))} aria-label={t("library.zoomIn")}>+</Button>
        <span className="self-center text-sm text-muted">{Math.round(zoom * 100)}%</span>
      </div>
      {pdf ? (
        <>
          <nav aria-label={t("library.pages")} className="-mx-4 flex gap-2 overflow-x-auto px-4 pb-2">
            {Array.from({ length: pdf.numPages }, (_, i) => (
              <a key={i} href={`#page-${i + 1}`} aria-label={t("library.page", { n: i + 1 })} className="shrink-0">
                <PdfPage pdf={pdf} n={i + 1} width={64} />
              </a>
            ))}
          </nav>
          <div className="overflow-auto" style={{ touchAction: "pan-x pan-y pinch-zoom" }}>
            <div className="flex flex-col items-center gap-3" aria-label={title}>
              {Array.from({ length: pdf.numPages }, (_, i) => (
                <PdfPage key={`${i}-${zoom}`} pdf={pdf} n={i + 1} width={width * zoom} id={`page-${i + 1}`} />
              ))}
            </div>
          </div>
        </>
      ) : url ? (
        <div className="overflow-auto rounded-xl border border-line bg-white" style={{ touchAction: "pan-x pan-y pinch-zoom" }}>
          {/* eslint-disable-next-line @next/next/no-img-element -- a private blob URL */}
          <img src={url} alt={title} style={{ width: `${zoom * 100}%`, maxWidth: "none" }} />
        </div>
      ) : null}
    </div>
  );
}
