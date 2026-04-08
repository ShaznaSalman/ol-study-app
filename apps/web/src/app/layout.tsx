import type { Metadata, Viewport } from "next";
import { InstallPrompt } from "@/components/pwa/InstallPrompt";
import { OfflineBanner } from "@/components/pwa/OfflineBanner";
import { ServiceWorker } from "@/components/pwa/ServiceWorker";
import { ToastProvider } from "@/components/ui/Toast";
import { toLocale } from "@/i18n";
import { I18nProvider } from "@/i18n/provider";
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
  return (
    <html lang={locale}>
      <body className="min-h-dvh antialiased">
        <I18nProvider locale={locale}>
          <ToastProvider>
            <OfflineBanner />
            {children}
            <InstallPrompt />
          </ToastProvider>
        </I18nProvider>
        <ServiceWorker />
      </body>
    </html>
  );
}
