"""Sinhala and Tamil in the generated PDFs (stage 17).

The builders' text goes through esc()/fmt(). For Sinhala and Tamil papers those functions are
wrapped so each run of Sinhala or Tamil letters is set in Noto Sans Sinhala / Noto Sans Tamil
(embedded, SIL Open Font License, bundled in ./fonts), while Latin text, numbers and formulae keep
the Helvetica-compatible font. Paragraph shaping (HarfBuzz via uharfbuzz) is switched on so vowel
signs and conjuncts are placed correctly.
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

FONT_DIR = Path(__file__).with_name("fonts")
FAMILIES = {"NotoSinhala": "NotoSansSinhala", "NotoTamil": "NotoSansTamil"}
# a run of the script's letters, joiners and the spaces/punctuation between them
SINHALA_RUN = re.compile(r"[඀-෿‌‍](?:[඀-෿‌‍\s.,;:?!'\"-]*[඀-෿‌‍])?")
TAMIL_RUN = re.compile(r"[஀-௿‌‍](?:[஀-௿‌‍\s.,;:?!'\"-]*[஀-௿‌‍])?")

_registered = False


def register_script_fonts() -> None:
    global _registered
    if _registered:
        return
    for name, file in FAMILIES.items():
        pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / f"{file}-Regular.ttf")))
        pdfmetrics.registerFont(TTFont(f"{name}-Bold", str(FONT_DIR / f"{file}-Bold.ttf")))
        pdfmetrics.registerFontFamily(name, normal=name, bold=f"{name}-Bold", italic=name, boldItalic=f"{name}-Bold")
    _registered = True


def wrap_scripts(markup: str) -> str:
    """Puts Sinhala and Tamil runs of already-escaped Paragraph markup into their fonts."""
    markup = SINHALA_RUN.sub(lambda m: f'<font name="NotoSinhala">{m.group(0)}</font>', markup)
    return TAMIL_RUN.sub(lambda m: f'<font name="NotoTamil">{m.group(0)}</font>', markup)


def _wrapped(esc):
    def wrapped(s):
        return wrap_scripts(esc(s))
    return wrapped


@contextmanager
def unicode_scripts(modules: list[object]) -> Iterator[None]:
    """While building a Sinhala/Tamil paper: wrapped esc() in each builder module, and shaping on."""
    register_script_fonts()
    saved: list[tuple[object, str, object]] = []
    for mod in modules:
        for attr in ("esc", "_esc"):
            orig = getattr(mod, attr, None)
            if callable(orig):
                saved.append((mod, attr, orig))
                setattr(mod, attr, _wrapped(orig))
    old_shaping = ParagraphStyle.defaults.get("shaping", 0)
    ParagraphStyle.defaults["shaping"] = 1
    try:
        yield
    finally:
        ParagraphStyle.defaults["shaping"] = old_shaping
        for mod, attr, orig in saved:
            setattr(mod, attr, orig)
