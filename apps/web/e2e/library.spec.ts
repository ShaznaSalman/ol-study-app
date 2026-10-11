import { expect, test, type Page } from "@playwright/test";
import { PDFDocument, StandardFonts } from "pdf-lib";
import { completeOnboarding, freeHandle, signInWithMagicLink, uniqueEmail } from "./helpers";

/** A real PDF padded to about 1 MB (a trailing comment, which PDF readers ignore). */
async function onePdfMegabyte(): Promise<Buffer> {
  const doc = await PDFDocument.create();
  const page = doc.addPage([595, 842]);
  page.drawText("My chemistry notes", { x: 72, y: 760, size: 24, font: await doc.embedFont(StandardFonts.Helvetica) });
  const bytes = Buffer.from(await doc.save());
  return Buffer.concat([bytes, Buffer.from(`\n%${" ".repeat(1_048_576 - bytes.length)}\n`)]);
}

async function newStudentInLibrary(page: Page) {
  await signInWithMagicLink(page, uniqueEmail("library"));
  await completeOnboarding(page, freeHandle());
  await page.goto("/library");
  await expect(page.getByRole("heading", { name: "My library" })).toBeVisible();
}

test("upload a 1 MB PDF, open it, go offline, open it again", async ({ page, context }) => {
  await newStudentInLibrary(page);
  await page.locator("#library-file").setInputFiles({ name: "chemistry.pdf", mimeType: "application/pdf", buffer: await onePdfMegabyte() });
  const item = page.getByTestId("upload-chemistry");
  await expect(item).toBeVisible({ timeout: 30_000 });
  await expect(page.getByTestId("usage")).toContainText("1.0 MB");

  await item.getByRole("link", { name: "chemistry" }).click();
  await expect(page.getByTestId("viewer").locator("canvas").first()).toBeVisible({ timeout: 20_000 });
  await page.evaluate(async () => { await navigator.serviceWorker.ready; });
  await page.reload();                                      // controlled by the service worker now
  await expect(page.getByTestId("viewer").locator("canvas").first()).toBeVisible({ timeout: 20_000 });

  await context.setOffline(true);
  await page.reload();
  await expect(page.getByText("Saved on this device for offline reading.")).toBeVisible({ timeout: 20_000 });
  await expect(page.getByTestId("viewer").locator("canvas").first()).toBeVisible();
  await context.setOffline(false);
});

test("an executable named notes.pdf is rejected within one minute, with the reason", async ({ page }) => {
  test.skip(!process.env.E2E_CONTENT_SERVICE, "needs the content service running (E2E_CONTENT_SERVICE=1)");
  await newStudentInLibrary(page);
  const exe = Buffer.concat([Buffer.from("MZ\x90\x00\x03\x00\x00\x00\x04\x00\x00\x00\xff\xff\x00\x00", "latin1"), Buffer.alloc(4096)]);
  await page.locator("#library-file").setInputFiles({ name: "notes.pdf", mimeType: "application/pdf", buffer: exe });
  await expect(page.getByTestId("upload-notes")).toBeVisible({ timeout: 30_000 });

  await expect.poll(async () => {
    await page.reload();
    return page.getByTestId("upload-notes").getByTestId("rejected").textContent().catch(() => null);
  }, { timeout: 60_000, intervals: [5_000] }).toBe("Removed: this is not a real PDF or photo");
});
