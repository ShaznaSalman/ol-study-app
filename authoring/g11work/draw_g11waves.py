# -*- coding: utf-8 -*-
"""Original diagrams for G11 Science Ch4 (Mechanical Waves)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, PolyLine, Polygon
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/Shazna Salman/OneDrive/Desktop/OL classes/ol-app/authoring/g11work/figs/figs_g11c4/"
os.makedirs(OUT, exist_ok=True)
GREY = HexColor('#555555'); BLUE = HexColor('#2f6fb0'); RED = HexColor('#c0352b')
F = 'Helvetica'

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow2(d, x1, y1, x2, y2, col):
    d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=1.2))
    for (xa, ya, xb, yb) in ((x1, y1, x2, y2), (x2, y2, x1, y1)):
        a = math.atan2(yb - ya, xb - xa)
        for s in (0.45, -0.45):
            d.add(Line(xb, yb, xb - 6 * math.cos(a - s), yb - 6 * math.sin(a - s), strokeColor=col, strokeWidth=1.2))

def wave():
    d = Drawing(340, 170)
    x0, y0, L, A = 30, 85, 120, 45
    d.add(Line(x0, y0, 325, y0, strokeColor=GREY, strokeWidth=0.8))
    d.add(Line(x0, 20, x0, 150, strokeColor=GREY, strokeWidth=0.8))
    pts = []
    for i in range(0, 291):
        x = x0 + i; pts += [x, y0 + A * math.sin(2 * math.pi * i / L)]
    d.add(PolyLine(pts, strokeColor=BLUE, strokeWidth=2))
    cx = x0 + L / 4
    arrow2(d, cx + L, y0 + A + 12, cx, y0 + A + 12, RED)
    d.add(String(cx + L / 2, y0 + A + 17, 'wavelength  λ', fontName=F, fontSize=11, textAnchor='middle', fillColor=RED))
    arrow2(d, cx + L + 25, y0, cx + L + 25, y0 + A, RED)
    d.add(String(cx + L + 30, y0 + A / 2, 'amplitude', fontName=F, fontSize=11, fillColor=RED))
    d.add(String(cx, y0 + A + 2, 'crest', fontName=F, fontSize=10, textAnchor='middle', fillColor=black))
    d.add(String(x0 + 3 * L / 4, y0 - A - 13, 'trough', fontName=F, fontSize=10, textAnchor='middle', fillColor=black))
    d.add(String(325, y0 - 13, 'distance', fontName=F, fontSize=10, textAnchor='end', fillColor=black))
    d.add(String(x0 + 4, 155, 'displacement', fontName=F, fontSize=10, fillColor=black))
    return d

def spectrum():
    d = Drawing(340, 120)
    bands = [('gamma', '#5e35b1'), ('X-ray', '#3949ab'), ('UV', '#1e88e5'), ('visible', '#43a047'),
             ('infrared', '#e53935'), ('micro-wave', '#fb8c00'), ('radio', '#6d4c41')]
    w = 46
    for i, (n, c) in enumerate(bands):
        x = 8 + i * w
        d.add(Rect(x, 50, w - 2, 32, fillColor=HexColor(c), strokeColor=None))
        d.add(String(x + (w - 2) / 2, 62, n, fontName=F, fontSize=9.5, textAnchor='middle', fillColor=HexColor('#ffffff')))
    d.add(Line(10, 30, 330, 30, strokeColor=GREY, strokeWidth=1.2))
    d.add(Polygon([10, 30, 18, 34, 18, 26], fillColor=GREY, strokeColor=None))
    d.add(Polygon([330, 30, 322, 34, 322, 26], fillColor=GREY, strokeColor=None))
    d.add(String(12, 14, 'high frequency, short wavelength', fontName=F, fontSize=10, fillColor=black))
    d.add(String(328, 14, 'low frequency, long wavelength', fontName=F, fontSize=10, textAnchor='end', fillColor=black))
    d.add(String(170, 98, 'all travel at 300 000 km per second in a vacuum', fontName=F, fontSize=10.5, textAnchor='middle', fillColor=black))
    return d

save(wave(), 'g11c4_wave'); save(spectrum(), 'g11c4_spectrum')
