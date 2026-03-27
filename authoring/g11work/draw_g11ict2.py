# -*- coding: utf-8 -*-
"""Original diagrams for G11 ICT Lesson 2 (Information Systems)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, String, Rect, Polygon
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11ict2') + '/'
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica'; FILL = HexColor('#e3eef9'); ST = HexColor('#1f4e79')

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow(d, x1, y1, x2, y2):
    d.add(Line(x1, y1, x2, y2, strokeColor=ST, strokeWidth=1.2)); a = math.atan2(y2 - y1, x2 - x1)
    d.add(Polygon([x2, y2, x2 - 7 * math.cos(a - 0.4), y2 - 7 * math.sin(a - 0.4), x2 - 7 * math.cos(a + 0.4), y2 - 7 * math.sin(a + 0.4)], fillColor=ST, strokeColor=None))

def sdlc():
    d = Drawing(345, 210)
    names = ['1 Requirements', '2 Design', '3 Coding', '4 Testing', '5 Deployment', '6 Maintenance']
    cx, cy, R = 172, 100, 75
    pos = []
    for i, n in enumerate(names):
        a = math.pi / 2 - i * 2 * math.pi / 6
        x, y = cx + R * math.cos(a) * 1.45, cy + R * math.sin(a)
        pos.append((x, y))
    for i in range(6):
        (x1, y1), (x2, y2) = pos[i], pos[(i + 1) % 6]
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy)
        arrow(d, x1 + dx / L * 32, y1 + dy / L * 16, x2 - dx / L * 32, y2 - dy / L * 16)
    for (x, y), n in zip(pos, names):
        d.add(Rect(x - 45, y - 11, 90, 22, rx=6, ry=6, fillColor=FILL, strokeColor=ST, strokeWidth=1))
        d.add(String(x, y - 3.5, n, fontName=F, fontSize=9, textAnchor='middle'))
    d.add(String(cx, cy - 3, 'SDLC', fontName='Helvetica-Bold', fontSize=12, textAnchor='middle', fillColor=ST))
    return d

def waterfall():
    d = Drawing(345, 160)
    names = ['Requirements', 'Design', 'Coding', 'Testing', 'Deployment', 'Maintenance']
    for i, n in enumerate(names):
        x, y = 6 + i * 52, 132 - i * 24
        d.add(Rect(x, y, 70, 20, fillColor=FILL, strokeColor=ST, strokeWidth=1))
        d.add(String(x + 35, y + 6.5, n, fontName=F, fontSize=8.5, textAnchor='middle'))
        if i < 5:
            arrow(d, x + 70, y + 10, x + 70 + 12, y + 10); d.add(Line(x + 82, y + 10, x + 82, y - 4 + 2, strokeColor=ST, strokeWidth=1.2))
    d.add(String(100, 10, 'Waterfall: finish each stage before the next', fontName=F, fontSize=9, textAnchor='middle', fillColor=ST))
    return d

save(sdlc(), 'ict2_sdlc'); save(waterfall(), 'ict2_waterfall')
