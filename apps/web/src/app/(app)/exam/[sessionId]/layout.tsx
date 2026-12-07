/** A Paper I sitting and its result: one question at a time reads best in a centred column, even on a wide screen. */
export default function FocusLayout({ children }: { children: React.ReactNode }) {
  return <div className="mx-auto w-full max-w-3xl">{children}</div>;
}
