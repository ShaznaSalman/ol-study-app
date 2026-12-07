import type { Metadata, Viewport } from "next";
import { headers } from "next/headers";
import { Delights } from "@/components/delight/Delights";
import { InstallPrompt } from "@/components/pwa/InstallPrompt";
import { OfflineBanner } from "@/components/pwa/OfflineBanner";
import { ServiceWorker } from "@/components/pwa/ServiceWorker";
import { ToastProvider } from "@/components/ui/Toast";
import { toLocale } from "@/i18n";
import { I18nProvider } from "@/i18n/provider";
import { LOOK_SCRIPT } from "@/lib/look";
import { getSession } from "@/lib/supabase/server";
import "./globals.css";

const APP_NAME = process.env.NEXT_PUBLIC_APP_NAME ?? "OL Study App";

export const metadata: Metadata = {
  title: { default: APP_NAME, template: `%s · ${APP_NAME}` },
  description: "Revision app for Sri Lankan GCE O/L students: quizzes, progress, study plans and papers.",
  applicationName: APP_NAME,
  appleWebApp: { capable: true, title: APP_NAME, statusBarStyle: "default" },
  icons: { icon: "/icons/icon-192.png", apple: "/icons/apple-touch-icon.png" },
};

export const viewport: Viewport = {
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: "#1f5f99" },
    { media: "(prefers-color-scheme: dark)", color: "#0c131c" },
  ],
  width: "device-width",
  initialScale: 1,
};

export default async function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  const { profile } = await getSession();
  const locale = toLocale(profile?.medium);
  // The CSP (middleware.ts) only runs inline scripts that carry this request's nonce.
  const nonce = (await headers()).get("x-nonce") ?? undefined;
  return (
    // The look script sets data-* attributes on <html> before React loads, and browsers hide a script's nonce
    // from the DOM: both differ from the server HTML on purpose, hence suppressHydrationWarning.
    <html lang={locale} suppressHydrationWarning>
      <head>
        <script nonce={nonce} suppressHydrationWarning dangerouslySetInnerHTML={{ __html: LOOK_SCRIPT }} />
      </head>
      <body className="min-h-dvh antialiased">
        <I18nProvider locale={locale}>
          <ToastProvider>
            <OfflineBanner />
            {children}
            <InstallPrompt />
            <Delights />
          </ToastProvider>
        </I18nProvider>
        <ServiceWorker />
      </body>
    </html>
  );
}
