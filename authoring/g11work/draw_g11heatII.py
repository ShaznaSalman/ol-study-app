# -*- coding: utf-8 -*-
"""Original diagrams for G11 Science Ch9 (Heat)."""
import os
from reportlab.graphics.shapes import Drawing, Line, String, Rect, PolyLine, Polygon
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c9') + '/'
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica'; GREY = HexColor('#555555')

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def heating_curve():
    d = Drawing(340, 200)
    x0, y0 = 40, 25
    d.add(Line(x0, y0, x0, 185, strokeColor=GREY, strokeWidth=1.2)); d.add(Line(x0, y0, 325, y0, strokeColor=GREY, strokeWidth=1.2))
    pts = [(x0, 45), (75, 70), (135, 70), (175, 135), (290, 135), (315, 170)]
    d.add(PolyLine([c for p in pts for c in p], strokeColor=HexColor('#c0352b'), strokeWidth=2.2))
    for y, t in ((70, '0 °C'), (135, '100 °C')):
        d.add(Line(x0 - 4, y, x0, y, strokeColor=GREY)); d.add(String(x0 - 6, y - 3, t, fontName=F, fontSize=9, textAnchor='end', fillColor=black))
        d.add(Line(x0, y, 75 if y == 70 else 175, y, strokeColor=HexColor('#cccccc'), strokeWidth=0.6, strokeDashArray=[2, 2]))
    d.add(String(105, 76, 'melting (fusion)', fontName=F, fontSize=9.5, textAnchor='middle', fillColor=black))
    d.add(String(105, 58, 'latent heat', fontName=F, fontSize=8.5, textAnchor='middle', fillColor=HexColor('#2f6fb0')))
    d.add(String(232, 141, 'boiling (vaporisation)', fontName=F, fontSize=9.5, textAnchor='middle', fillColor=black))
    d.add(String(232, 123, 'latent heat', fontName=F, fontSize=8.5, textAnchor='middle', fillColor=HexColor('#2f6fb0')))
    d.add(String(50, 92, 'ice', fontName=F, fontSize=9, fillColor=black)); d.add(String(170, 98, 'water', fontName=F, fontSize=9, fillColor=black)); d.add(String(300, 150, 'steam', fontName=F, fontSize=9, fillColor=black))
    d.add(String(180, 8, 'heat supplied (time)', fontName=F, fontSize=9.5, textAnchor='middle', fillColor=black))
    d.add(String(x0 + 3, 190, 'temperature', fontName=F, fontSize=9.5, fillColor=black))
    return d

def flask():
    d = Drawing(345, 210)
    d.add(Rect(95, 20, 110, 160, rx=14, ry=14, fillColor=HexColor('#e6e6e6'), strokeColor=GREY, strokeWidth=1.2))
    d.add(Rect(105, 30, 90, 140, rx=10, ry=10, fillColor=HexColor('#ffffff'), strokeColor=HexColor('#9aa6b2'), strokeWidth=2))
    d.add(Rect(113, 38, 74, 124, rx=8, ry=8, fillColor=HexColor('#cfe3f3'), strokeColor=HexColor('#9aa6b2'), strokeWidth=2))
    d.add(Rect(128, 162, 44, 30, fillColor=HexColor('#c9a77a'), strokeColor=GREY, strokeWidth=1))
    labels = [(205, 185, 'insulating stopper', 160), (205, 120, 'vacuum between walls', 108), (205, 80, 'silvered glass walls', 115), (205, 40, 'outer case', 200)]
    for x, y, t, tx in labels:
        d.add(Line(tx, y if y != 185 else 177, x + 10, y, strokeColor=GREY, strokeWidth=0.8))
        d.add(String(x + 13, y - 3, t, fontName=F, fontSize=9.5, fillColor=black))
    d.add(String(150, 5, 'Thermos flask', fontName='Helvetica-Bold', fontSize=10, textAnchor='middle', fillColor=black))
    return d

save(heating_curve(), 'g11c9_curve'); save(flask(), 'g11c9_flask')
