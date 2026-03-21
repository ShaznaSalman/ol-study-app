# -*- coding: utf-8 -*-
"""Original diagrams for G11 Science Ch15 (Biosphere)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, String, Rect, Polygon, PolyLine
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c15') + '/'
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica'
RED = HexColor('#c0352b'); BLUE = HexColor('#2f6fb0'); GREEN = HexColor('#2e7d32'); GREY = HexColor('#777777')

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def growth():
    d = Drawing(345, 190)
    x0, y0, w, h = 40, 30, 280, 130
    d.add(Line(x0, y0, x0 + w, y0, strokeColor=black, strokeWidth=1.2))
    d.add(Line(x0, y0, x0, y0 + h + 10, strokeColor=black, strokeWidth=1.2))
    K = 115
    pts = []
    for i in range(141):
        t = i / 140.0 * 10
        pts += [x0 + i * 2, y0 + K / (1 + math.exp(-(t - 5) * 1.25))]
    d.add(PolyLine(pts, strokeColor=BLUE, strokeWidth=2.2))
    d.add(Line(x0, y0 + K, x0 + w, y0 + K, strokeColor=RED, strokeWidth=1, strokeDashArray=[4, 3]))
    d.add(String(x0 + w - 2, y0 + K + 5, 'carrying capacity', fontName=F, fontSize=9, textAnchor='end', fillColor=RED))
    for xx, lab in ((x0 + 25, '1 lag'), (x0 + 120, '2 log'), (x0 + 180, '3 decline'), (x0 + 245, '4 stationary')):
        d.add(String(xx, y0 + 8, lab, fontName=F, fontSize=9, textAnchor='middle', fillColor=GREEN))
    d.add(String(x0 + w / 2, 10, 'time', fontName=F, fontSize=9.5, textAnchor='middle'))
    d.add(String(x0 + 4, y0 + h + 4, 'number', fontName=F, fontSize=9.5))
    d.add(String(x0 + w / 2, 178, 'S-shaped (sigmoid) growth curve', fontName='Helvetica-Bold', fontSize=10, textAnchor='middle'))
    return d

def pyramid():
    d = Drawing(345, 170)
    cx = 120
    rows = [('producers  10 000 kJ', 200, GREEN), ('primary consumers  1 000 kJ', 150, HexColor('#7cb342')),
            ('secondary consumers  100 kJ', 100, HexColor('#f9a825')), ('tertiary  10 kJ', 55, RED)]
    y = 20
    for lab, wd, col in rows:
        d.add(Rect(cx - wd / 2, y, wd, 28, fillColor=col, strokeColor=black, strokeWidth=0.8))
        d.add(String(cx + 108, y + 10, lab, fontName=F, fontSize=9, fillColor=black))
        y += 30
    d.add(String(cx + 60, 150, 'Energy pyramid: only about 10% passes up', fontName='Helvetica-Bold', fontSize=9.5, textAnchor='middle'))
    d.add(String(cx + 60, 6, '90% lost as heat at each level', fontName=F, fontSize=9, textAnchor='middle', fillColor=GREY))
    return d

save(growth(), 'g11c15_growth'); save(pyramid(), 'g11c15_pyramid')
