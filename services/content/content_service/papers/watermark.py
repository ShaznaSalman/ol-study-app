"""Per-download watermark: a footer 'Downloaded by <handle> on <date>' and a faint diagonal handle
on every page, stamped on a copy with PyMuPDF. The font is embedded (subset)."""

from __future__ import annotations

import datetime as dt

import pymupdf

from .fonts import find_fonts

_COLOMBO = dt.timezone(dt.timedelta(hours=5, minutes=30), "Asia/Colombo")  # no daylight saving
_font: pymupdf.Font | None = None
_font_file: str | None = None


def _font_path() -> str:
    global _font_file
    if _font_file is None:
        _font_file = str(find_fonts()[0])
    return _font_file


def _measure(text: str, size: float) -> float:
    global _font
    if _font is None:
        _font = pymupdf.Font(fontfile=_font_path())
    return _font.text_length(text, fontsize=size)


def footer_text(handle: str, when: dt.datetime | None = None, label: str = "Downloaded by") -> str:
    day = (when or dt.datetime.now(_COLOMBO)).astimezone(_COLOMBO)
    return f"{label} {handle} on {day.day} {day:%B %Y}"


def stamp(pdf: bytes, handle: str, when: dt.datetime | None = None, label: str = "Downloaded by") -> bytes:
    """handle is a student's handle, or a class code for a class set (label "Class set")."""
    text = footer_text(handle, when, label)
    with pymupdf.open(stream=pdf, filetype="pdf") as doc:
        font = _font_path()
        for page in doc:
            r = page.rect
            size = 7.0
            w = _measure(text, size)
            page.insert_text(((r.width - w) / 2, r.height - 12), text, fontsize=size, fontname="olwm",
                             fontfile=font, color=(0.3, 0.3, 0.3))
            big = min(r.width, r.height) / max(3.5, len(handle) * 0.9)
            bw = _measure(handle, big)
            centre = pymupdf.Point(r.width / 2, r.height / 2)
            page.insert_text((centre.x - bw / 2, centre.y + big / 3), handle, fontsize=big, fontname="olwm",
                             fontfile=font, color=(0.5, 0.5, 0.5), fill_opacity=0.08,
                             morph=(centre, pymupdf.Matrix(45)))
        doc.subset_fonts()
        return doc.tobytes(garbage=3, deflate=True)
