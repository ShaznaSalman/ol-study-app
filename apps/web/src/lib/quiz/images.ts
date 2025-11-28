import { getPublicEnv } from "@/lib/env";

/** Public URL of a question image in the content-images bucket (images hold no answers). */
export function contentImageUrl(path: string): string {
  const base = getPublicEnv().supabaseUrl.replace(/\/$/, "");
  return `${base}/storage/v1/object/public/content-images/${path.split("/").map(encodeURIComponent).join("/")}`;
}
