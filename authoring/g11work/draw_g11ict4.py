# -*- coding: utf-8 -*-
"""Original diagrams for G11 ICT Lesson 4 (Multimedia)."""
import os
from reportlab.graphics.shapes import Drawing, Line, String, Rect, Circle
from reportlab.lib.colors import HexColor, Color, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11ict4') + '/'
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica'; FB = 'Helvetica-Bold'; ST = HexColor('#1f4e79')

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def models():
    d = Drawing(345, 150)
    def trio(cx, cy, cols, names, title):
        r = 30
        for (dx, dy), c in zip(((-16, 10), (16, 10), (0, -16)), cols):
            d.add(Circle(cx + dx, cy + dy, r, fillColor=Color(c[0], c[1], c[2], alpha=0.55), strokeColor=None))
        for (dx, dy), n in zip(((-44, 40), (44, 40), (0, -56)), names):
            d.add(String(cx + dx, cy + dy, n, fontName=F, fontSize=9, textAnchor='middle'))
        d.add(String(cx, 138, title, fontName=FB, fontSize=10, textAnchor='middle', fillColor=ST))
    trio(85, 70, [(1, 0, 0), (0, 0.8, 0), (0, 0, 1)], ['Red', 'Green', 'Blue'], 'RGB: screens (light)')
    trio(260, 70, [(0, 0.85, 0.9), (0.9, 0, 0.6), (1, 0.9, 0)], ['Cyan', 'Magenta', 'Yellow'], 'CMYK: printing (ink) + Black')
    return d

def frames():
    d = Drawing(345, 95)
    x0, w = 10, 13
    for i in range(24):
        key = i in (0, 23)
        d.add(Rect(x0 + i * w, 40, w, 24, fillColor=HexColor('#1f4e79') if key else HexColor('#cfe0f3'), strokeColor=white, strokeWidth=0.8))
    d.add(String(x0 + 6, 70, '1', fontName=F, fontSize=8.5, textAnchor='middle'))
    d.add(String(x0 + 23 * w + 6, 70, '24', fontName=F, fontSize=8.5, textAnchor='middle'))
    d.add(String(x0 + 6, 26, 'key frame', fontName=F, fontSize=9, textAnchor='start'))
    d.add(String(x0 + 24 * w, 26, 'key frame', fontName=F, fontSize=9, textAnchor='end'))
    d.add(String(x0 + 12 * w, 26, '22 tween frames made by the software', fontName=F, fontSize=9, textAnchor='middle', fillColor=ST))
    d.add(String(172, 82, 'Motion tween at 24 frames per second', fontName=FB, fontSize=10, textAnchor='middle'))
    return d

save(models(), 'ict4_models'); save(frames(), 'ict4_frames')
