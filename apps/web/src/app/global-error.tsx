"use client";

import { useEffect } from "react";
import { reportError } from "@/lib/monitoring";

/** Last-resort boundary: the root layout itself failed, so no providers or styles can be assumed. */
export default function GlobalError({ error, reset }: { error: Error & { digest?: string }; reset: () => void }) {
  useEffect(() => { reportError(error); }, [error]);
  return (
    <html lang="en">
      <body style={{ fontFamily: "system-ui, sans-serif", padding: "3rem 1rem", textAlign: "center" }}>
        <h1>Something went wrong</h1>
        <p>Please try again.</p>
        <button type="button" onClick={reset} style={{ minHeight: 44, padding: "0 1rem", fontSize: 16 }}>Try again</button>
      </body>
    </html>
  );
}
