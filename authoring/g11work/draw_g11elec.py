# -*- coding: utf-8 -*-
"""Original diagrams for G11 Science Ch11 (Electronics)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, String, Rect, Polygon, PolyLine, Circle
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c11') + '/'
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica'; GREY = HexColor('#555555'); BLUE = HexColor('#2f6fb0')

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def wave(d, x0, y0, w, h, kind, label):
    d.add(Line(x0, y0, x0 + w, y0, strokeColor=GREY, strokeWidth=0.8)); d.add(Line(x0, y0 - h - 4, x0, y0 + h + 6, strokeColor=GREY, strokeWidth=0.8))
    pts = []
    for i in range(0, w + 1):
        v = math.sin(2 * math.pi * i / (w / 2.0))
        if kind == 'half': v = max(v, 0)
        if kind == 'full': v = abs(v)
        if kind == 'smooth': v = 0.85 + 0.15 * abs(math.cos(2 * math.pi * i / (w / 2.0)))
        pts += [x0 + i, y0 + h * v]
    d.add(PolyLine(pts, strokeColor=BLUE, strokeWidth=1.8))
    d.add(String(x0 + w / 2, y0 - h - 16, label, fontName=F, fontSize=9.5, textAnchor='middle', fillColor=black))

def rect_waves():
    d = Drawing(345, 120)
    wave(d, 8, 60, 70, 28, 'ac', 'AC input')
    wave(d, 92, 60, 70, 28, 'half', 'half-wave')
    wave(d, 176, 60, 70, 28, 'full', 'full-wave (bridge)')
    wave(d, 262, 60, 70, 28, 'smooth', 'smoothed')
    return d

def symbols():
    d = Drawing(345, 120)
    # diode
    d.add(Line(10, 70, 40, 70, strokeColor=black, strokeWidth=1.5)); d.add(Polygon([40, 58, 40, 82, 60, 70], fillColor=black, strokeColor=None))
    d.add(Line(60, 58, 60, 82, strokeColor=black, strokeWidth=2)); d.add(Line(60, 70, 90, 70, strokeColor=black, strokeWidth=1.5))
    d.add(String(50, 40, 'diode', fontName=F, fontSize=10, textAnchor='middle', fillColor=black))
    d.add(String(38, 90, 'A', fontName=F, fontSize=9, fillColor=black)); d.add(String(62, 90, 'K', fontName=F, fontSize=9, fillColor=black))
    # LED
    x = 120
    d.add(Line(x, 70, x + 25, 70, strokeColor=black, strokeWidth=1.5)); d.add(Polygon([x + 25, 58, x + 25, 82, x + 45, 70], fillColor=black, strokeColor=None))
    d.add(Line(x + 45, 58, x + 45, 82, strokeColor=black, strokeWidth=2)); d.add(Line(x + 45, 70, x + 70, 70, strokeColor=black, strokeWidth=1.5))
    for dx in (0, 8):
        d.add(Line(x + 34 + dx, 84, x + 44 + dx, 96, strokeColor=HexColor('#e2a93b'), strokeWidth=1.3))
    d.add(String(x + 35, 40, 'LED', fontName=F, fontSize=10, textAnchor='middle', fillColor=black))
    # npn transistor
    x = 255
    d.add(Circle(x + 30, 70, 24, fillColor=None, strokeColor=black, strokeWidth=1.2))
    d.add(Line(x + 22, 56, x + 22, 84, strokeColor=black, strokeWidth=2.2)); d.add(Line(x, 70, x + 22, 70, strokeColor=black, strokeWidth=1.5))
    d.add(Line(x + 22, 76, x + 40, 92, strokeColor=black, strokeWidth=1.5)); d.add(Line(x + 22, 64, x + 40, 48, strokeColor=black, strokeWidth=1.5))
    d.add(Polygon([x + 40, 48, x + 31, 50, x + 37, 57], fillColor=black, strokeColor=None))
    d.add(String(x - 4, 74, 'B', fontName=F, fontSize=9, fillColor=black)); d.add(String(x + 42, 96, 'C', fontName=F, fontSize=9, fillColor=black)); d.add(String(x + 42, 38, 'E', fontName=F, fontSize=9, fillColor=black))
    d.add(String(x + 30, 20, 'npn transistor', fontName=F, fontSize=10, textAnchor='middle', fillColor=black))
    d.add(String(50, 20, 'current A → K only', fontName=F, fontSize=8.5, textAnchor='middle', fillColor=GREY))
    return d

save(rect_waves(), 'g11c11_waves'); save(symbols(), 'g11c11_symbols')
