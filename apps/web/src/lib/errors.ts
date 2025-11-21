/**
 * Database functions raise short stable codes (stage 4, 6). The UI turns them into messages via
 * i18n keys "errors.<code>"; anything unknown becomes errors.generic and is reported.
 */

const KNOWN_ERROR_CODES = [
  "not_signed_in", "not_owner", "session_closed", "already_answered", "not_in_session", "rate_limited",
  "invalid_handle", "handle_taken", "handle_not_allowed", "too_soon", "invalid_code", "class_archived",
  "class_full", "too_many_classes", "invalid_grade", "invalid_subjects", "invalid_medium",
  "invalid_exam_year", "already_onboarded", "try_again", "session_expired", "no_questions", "chapter_not_found",
  "not_submitted",
] as const;

type ErrorCode = (typeof KNOWN_ERROR_CODES)[number] | "generic" | "offline";

type RpcError = { message?: string; details?: string | null; code?: string } | null | undefined;

/** The stable code carried by a Supabase/PostgREST error, or "generic". */
export function errorCode(error: RpcError): ErrorCode {
  const msg = error?.message ?? "";
  if ((KNOWN_ERROR_CODES as readonly string[]).includes(msg)) return msg as ErrorCode;
  if (/Failed to fetch|NetworkError|network/i.test(msg)) return "offline";
  return "generic";
}
