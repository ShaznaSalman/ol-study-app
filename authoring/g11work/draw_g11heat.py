# -*- coding: utf-8 -*-
"""Energy level diagrams for G11 Science Ch8 (original)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, String, Polygon
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c8') + '/'
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica'; GREY = HexColor('#555555'); RED = HexColor('#c0352b'); BLUE = HexColor('#2f6fb0')

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow(d, x, y1, y2, col):
    d.add(Line(x, y1, x, y2, strokeColor=col, strokeWidth=1.8))
    s = 1 if y2 > y1 else -1
    d.add(Polygon([x, y2, x - 5, y2 - 8 * s, x + 5, y2 - 8 * s], fillColor=col, strokeColor=None))

def panel(d, x0, title, up):
    d.add(Line(x0, 20, x0, 150, strokeColor=GREY, strokeWidth=1.2))
    d.add(Line(x0, 20, x0 + 150, 20, strokeColor=GREY, strokeWidth=1.2))
    d.add(String(x0 - 4, 154, 'energy', fontName=F, fontSize=9.5, fillColor=black))
    d.add(String(x0 + 75, 6, 'progress of reaction', fontName=F, fontSize=9, textAnchor='middle', fillColor=black))
    hi, lo = 120, 55
    r, p = (lo, hi) if up else (hi, lo)
    d.add(Line(x0 + 15, r, x0 + 70, r, strokeColor=black, strokeWidth=2.2))
    d.add(Line(x0 + 85, p, x0 + 140, p, strokeColor=black, strokeWidth=2.2))
    d.add(String(x0 + 42, r + 6, 'reactants', fontName=F, fontSize=9.5, textAnchor='middle', fillColor=black))
    d.add(String(x0 + 112, p + 6, 'products', fontName=F, fontSize=9.5, textAnchor='middle', fillColor=black))
    col = BLUE if up else RED
    arrow(d, x0 + 78, r, p, col)
    d.add(String(x0 + 75, 168, title, fontName='Helvetica-Bold', fontSize=10.5, textAnchor='middle', fillColor=col))
    d.add(String(x0 + 75, 33, 'heat absorbed' if up else 'heat released', fontName=F, fontSize=9.5, textAnchor='middle', fillColor=col))

def both():
    d = Drawing(350, 180)
    panel(d, 15, 'Exothermic', False)
    panel(d, 190, 'Endothermic', True)
    return d

save(both(), 'g11c8_levels')
