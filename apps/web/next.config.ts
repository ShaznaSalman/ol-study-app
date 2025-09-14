import type { NextConfig } from "next";

// The Content-Security-Policy (with a per-request nonce) is set in src/middleware.ts.
const securityHeaders = [
  { key: "X-Content-Type-Options", value: "nosniff" },
  { key: "X-Frame-Options", value: "DENY" },
  { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
  { key: "Strict-Transport-Security", value: "max-age=63072000; includeSubDomains; preload" },
  { key: "Cross-Origin-Opener-Policy", value: "same-origin" },
];
const NO_DEVICES = "camera=(), microphone=(), geolocation=()";

// Question images come from the Supabase Storage public bucket.
const supabase = new URL(process.env.NEXT_PUBLIC_SUPABASE_URL ?? "http://localhost:54321");

const nextConfig: NextConfig = {
  poweredByHeader: false,
  images: {
    remotePatterns: [{
      protocol: supabase.protocol.replace(":", "") as "http" | "https",
      hostname: supabase.hostname,
      port: supabase.port,
      pathname: "/storage/v1/object/public/content-images/**",
    }],
    deviceSizes: [360, 480, 640, 828],
    imageSizes: [160, 320],
  },
  async headers() {
    return [
      { source: "/:path*", headers: securityHeaders },
      // camera only where students photograph their notes; nothing else uses devices
      { source: "/((?!library).*)", headers: [{ key: "Permissions-Policy", value: NO_DEVICES }] },
      { source: "/library/:path*", headers: [{ key: "Permissions-Policy", value: "camera=(self), microphone=(), geolocation=()" }] },
      { source: "/library", headers: [{ key: "Permissions-Policy", value: "camera=(self), microphone=(), geolocation=()" }] },
      // The service worker must always be re-checked so updates reach phones quickly.
      { source: "/sw.js", headers: [{ key: "Cache-Control", value: "no-cache, no-store, must-revalidate" },
                                   { key: "Service-Worker-Allowed", value: "/" }] },
    ];
  },
};

export default nextConfig;
