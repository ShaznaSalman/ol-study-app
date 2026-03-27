# -*- coding: utf-8 -*-
"""Original diagrams for G11 Science Ch13 (Electromagnetism)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, String, Rect, Polygon, Circle
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c13') + '/'
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica'; GREY = HexColor('#555555')
RED = HexColor('#c0352b'); BLUE = HexColor('#2f6fb0'); GREEN = HexColor('#2e7d32')

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow(d, x1, y1, x2, y2, col, w=2.2):
    d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=w)); a = math.atan2(y2 - y1, x2 - x1)
    d.add(Polygon([x2, y2, x2 - 9 * math.cos(a - 0.4), y2 - 9 * math.sin(a - 0.4), x2 - 9 * math.cos(a + 0.4), y2 - 9 * math.sin(a + 0.4)], fillColor=col, strokeColor=None))

def hand(d, x0, title, labels):
    ox, oy = x0 + 60, 55
    arrow(d, ox, oy, ox, oy + 70, labels[0][1]); d.add(String(ox, oy + 76, labels[0][0], fontName=F, fontSize=9.5, textAnchor='middle', fillColor=labels[0][1]))
    arrow(d, ox, oy, ox + 70, oy, labels[1][1]); d.add(String(ox + 74, oy - 3, labels[1][0], fontName=F, fontSize=9.5, fillColor=labels[1][1]))
    arrow(d, ox, oy, ox - 35, oy - 32, labels[2][1]); d.add(String(x0 + 6, oy - 46, labels[2][0], fontName=F, fontSize=9.5, fillColor=labels[2][1]))
    d.add(String(ox + 15, 160, title, fontName='Helvetica-Bold', fontSize=10.5, textAnchor='middle', fillColor=black))

def rules():
    d = Drawing(350, 175)
    hand(d, 0, "Left hand: motor", [("thumb: force (motion)", RED), ("first: field", BLUE), ("second: current", GREEN)])
    hand(d, 178, "Right hand: generator", [("thumb: motion", RED), ("first: field", BLUE), ("second: induced current", GREEN)])
    return d

def transformer():
    d = Drawing(340, 160)
    d.add(Rect(90, 30, 160, 100, fillColor=None, strokeColor=HexColor('#777777'), strokeWidth=14))
    for i in range(6):
        y = 45 + i * 13
        d.add(Line(76, y, 104, y + 6, strokeColor=HexColor('#c97b3a'), strokeWidth=2))
    for i in range(10):
        y = 38 + i * 9
        d.add(Line(236, y, 264, y + 5, strokeColor=HexColor('#c97b3a'), strokeWidth=2))
    d.add(String(90, 144, 'primary (Np turns)', fontName=F, fontSize=9.5, textAnchor='middle', fillColor=black))
    d.add(String(250, 144, 'secondary (Ns turns)', fontName=F, fontSize=9.5, textAnchor='middle', fillColor=black))
    d.add(String(40, 80, 'AC in Vp', fontName=F, fontSize=9.5, textAnchor='middle', fillColor=BLUE))
    d.add(String(305, 80, 'AC out Vs', fontName=F, fontSize=9.5, textAnchor='middle', fillColor=RED))
    d.add(String(170, 76, 'soft iron core', fontName=F, fontSize=9.5, textAnchor='middle', fillColor=black))
    d.add(String(170, 8, 'Step-up: Ns > Np    Step-down: Ns < Np', fontName=F, fontSize=9.5, textAnchor='middle', fillColor=black))
    return d

save(rules(), 'g11c13_rules'); save(transformer(), 'g11c13_transformer')
