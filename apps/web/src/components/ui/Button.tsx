import { forwardRef } from "react";

type Variant = "primary" | "secondary" | "ghost" | "danger";

const VARIANTS: Record<Variant, string> = {
  primary: "pixel-btn bg-brand text-white hover:bg-brand-strong disabled:bg-neutral-400",
  secondary: "pixel-btn bg-surface text-ink hover:bg-surface-muted disabled:text-neutral-400",
  ghost: "font-pixel text-brand-text hover:bg-surface-muted disabled:text-neutral-400",
  danger: "pixel-btn bg-danger text-white hover:brightness-110 disabled:bg-neutral-400",
};

type ButtonProps = React.ButtonHTMLAttributes<HTMLButtonElement> & {
  variant?: Variant;
  block?: boolean;
  busy?: boolean;
};

/**
 * Every button is at least 44 px tall (touch target) and shows a busy state without changing width.
 * Styled as a chunky 8-bit game button (pixel-btn in globals.css) that presses in when clicked.
 */
export const Button = forwardRef<HTMLButtonElement, ButtonProps>(function Button(
  { variant = "primary", block, busy, className = "", disabled, children, type = "button", ...rest }, ref) {
  return (
    <button
      ref={ref}
      type={type}
      disabled={disabled || busy}
      aria-busy={busy || undefined}
      className={`inline-flex min-h-11 items-center justify-center gap-2 rounded-xl px-4 text-base font-medium
        transition-colors focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2
        focus-visible:outline-brand disabled:cursor-not-allowed ${VARIANTS[variant]} ${block ? "w-full" : ""} ${className}`}
      {...rest}
    >
      {children}
    </button>
  );
});
