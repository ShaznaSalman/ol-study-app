import { describe, expect, it } from "vitest";
import { stripImageMetadata } from "./image";

const enc = (s: string) => Array.from(s, (c) => c.charCodeAt(0));
const has = (bytes: Uint8Array, needle: number[]) =>
  bytes.some((_, i) => needle.every((v, k) => bytes[i + k] === v));

/** A minimal JPEG: SOI, APP0 (JFIF), APP1 (Exif with a GPS IFD tag and coordinates), SOS + data, EOI. */
function jpegWithGps(): Uint8Array {
  const exif = [...enc("Exif"), 0, 0, ...enc("MM"), 0, 0x2a, 0, 0, 0, 8,
                0, 1, 0x88, 0x25, 0, 4, 0, 0, 0, 1, 0, 0, 0, 26,   // tag 0x8825 = GPS IFD
                ...enc("GPS 6.9271N 79.8612E")];
  const app1 = [0xff, 0xe1, ((exif.length + 2) >> 8) & 0xff, (exif.length + 2) & 0xff, ...exif];
  const jfif = [...enc("JFIF"), 0, 1, 1, 0, 0, 1, 0, 1, 0, 0];
  const app0 = [0xff, 0xe0, 0, jfif.length + 2, ...jfif];
  const sos = [0xff, 0xda, 0, 8, 1, 1, 0, 0, 0x3f, 0, 0x12, 0x34, 0x56];
  return Uint8Array.from([0xff, 0xd8, ...app0, ...app1, ...sos, 0xff, 0xd9]);
}

function pngWithExif(): Uint8Array {
  const chunk = (type: string, data: number[]) => [0, 0, 0, data.length, ...enc(type), ...data, 0, 0, 0, 0];
  return Uint8Array.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a,
    ...chunk("IHDR", [0, 0, 0, 1, 0, 0, 0, 1, 8, 2, 0, 0, 0]),
    ...chunk("eXIf", [...enc("MM"), 0x88, 0x25, ...enc("GPS")]),
    ...chunk("tEXt", enc("Location\0Colombo")),
    ...chunk("IDAT", [1, 2, 3]),
    ...chunk("IEND", [])]);
}

describe("stripImageMetadata", () => {
  it("removes EXIF and the GPS tag from a JPEG, keeping the image data", () => {
    const src = jpegWithGps();
    expect(has(src, enc("Exif"))).toBe(true);
    const out = stripImageMetadata(src, "image/jpeg");
    expect(has(out, enc("Exif"))).toBe(false);
    expect(has(out, [0x88, 0x25])).toBe(false);
    expect(has(out, enc("GPS"))).toBe(false);
    expect(has(out, enc("JFIF"))).toBe(true);                          // APP0 kept
    expect(has(out, [0xff, 0xda, 0, 8, 1, 1, 0, 0, 0x3f, 0, 0x12, 0x34, 0x56, 0xff, 0xd9])).toBe(true);
    expect(out.length).toBeLessThan(src.length);
  });
  it("removes eXIf and text chunks from a PNG", () => {
    const out = stripImageMetadata(pngWithExif(), "image/png");
    expect(has(out, enc("eXIf"))).toBe(false);
    expect(has(out, enc("Colombo"))).toBe(false);
    expect(has(out, enc("IDAT"))).toBe(true);
    expect(has(out, enc("IEND"))).toBe(true);
  });
  it("leaves PDFs alone", () => {
    const pdf = Uint8Array.from(enc("%PDF-1.7 GPS"));
    expect(stripImageMetadata(pdf, "application/pdf")).toBe(pdf);
  });
});
