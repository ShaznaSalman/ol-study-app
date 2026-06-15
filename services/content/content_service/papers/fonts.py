"""Embedded fonts for every generated PDF.

The authoring builders use ReportLab's built-in Helvetica, which is NOT embedded in the PDF. Here
the Helvetica names are re-registered as TrueType fonts that are metric-compatible with Helvetica
(Liberation Sans, or Arial on Windows), so the layout stays identical and the fonts are embedded.
"""

from __future__ import annotations

import os
from pathlib import Path

from reportlab.graphics import shapes
from reportlab.lib.fonts import addMapping
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# (regular, bold, italic, bold italic) per candidate family, in order of preference.
_FAMILIES = [
    ("LiberationSans-Regular.ttf", "LiberationSans-Bold.ttf", "LiberationSans-Italic.ttf", "LiberationSans-BoldItalic.ttf"),
    ("arial.ttf", "arialbd.ttf", "ariali.ttf", "arialbi.ttf"),
]
_DIRS = [
    os.environ.get("PAPER_FONT_DIR", ""),
    "/usr/share/fonts/truetype/liberation",
    "/usr/share/fonts/truetype/liberation2",
    "/usr/share/fonts/liberation-sans",
    "C:/Windows/Fonts",
]
_NAMES = ("Helvetica", "Helvetica-Bold", "Helvetica-Oblique", "Helvetica-BoldOblique")


class FontsMissing(RuntimeError):
    pass


def find_fonts() -> tuple[Path, Path, Path, Path]:
    for d in filter(None, _DIRS):
        for family in _FAMILIES:
            paths = tuple(Path(d) / f for f in family)
            # Windows file names are case-insensitive; Linux ones are exact.
            if all(p.exists() for p in paths):
                return paths  # type: ignore[return-value]
    raise FontsMissing("No Helvetica-compatible TrueType font found. Install fonts-liberation or set PAPER_FONT_DIR.")


_registered: Path | None = None


def register_fonts() -> Path:
    """Registers the embedded fonts under the Helvetica names (once). Returns the regular font file."""
    global _registered
    if _registered is None:
        paths = find_fonts()
        for name, path in zip(_NAMES, paths, strict=True):
            pdfmetrics.registerFont(TTFont(name, str(path)))
        for bold, italic, name in ((0, 0, _NAMES[0]), (1, 0, _NAMES[1]), (0, 1, _NAMES[2]), (1, 1, _NAMES[3])):
            addMapping("Helvetica", bold, italic, name)
        pdfmetrics.registerFontFamily("Helvetica", normal=_NAMES[0], bold=_NAMES[1], italic=_NAMES[2], boldItalic=_NAMES[3])
        # Drawings (e.g. the activity card's test-tube icon) otherwise declare an unembedded Times-Roman.
        shapes.STATE_DEFAULTS["fontName"] = "Helvetica"
        _registered = paths[0]
    return _registered
