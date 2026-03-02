import { forwardRef, useId } from "react";

type FieldProps = React.InputHTMLAttributes<HTMLInputElement> & {
  label: string;
  hint?: React.ReactNode;
  error?: string | null;
  status?: React.ReactNode;
};

/** Labelled input. Hint, status and error are linked through aria-describedby; errors set aria-invalid. */
export const Field = forwardRef<HTMLInputElement, FieldProps>(function Field(
  { label, hint, error, status, id, className = "", ...rest }, ref) {
  const auto = useId();
  const inputId = id ?? auto;
  const hintId = hint ? `${inputId}-hint` : undefined;
  const statusId = status ? `${inputId}-status` : undefined;
  const errorId = error ? `${inputId}-error` : undefined;
  const describedBy = [hintId, statusId, errorId].filter(Boolean).join(" ") || undefined;
  return (
    <div className="flex flex-col gap-1.5">
      <label htmlFor={inputId} className="text-base font-medium">{label}</label>
      <input
        ref={ref}
        id={inputId}
        aria-invalid={error ? true : undefined}
        aria-describedby={describedBy}
        className={`min-h-11 rounded-xl border bg-surface px-3 text-base text-ink placeholder:text-muted
          focus-visible:outline focus-visible:outline-2 focus-visible:outline-brand
          ${error ? "border-danger" : "border-line"} ${className}`}
        {...rest}
      />
      {hint ? <p id={hintId} className="text-sm text-muted">{hint}</p> : null}
      {status ? <p id={statusId} className="text-sm text-muted" aria-live="polite">{status}</p> : null}
      {error ? <p id={errorId} role="alert" className="text-sm text-danger">{error}</p> : null}
    </div>
  );
});
