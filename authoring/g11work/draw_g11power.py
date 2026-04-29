# -*- coding: utf-8 -*-
"""Domestic circuit block diagram for G11 Science Ch10 (original)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, String, Rect, Polygon
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c10') + '/'
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica'; GREY = HexColor('#555555')

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow(d, x1, y1, x2, y2):
    d.add(Line(x1, y1, x2, y2, strokeColor=GREY, strokeWidth=1.3)); a = math.atan2(y2 - y1, x2 - x1)
    d.add(Polygon([x2, y2, x2 - 7 * math.cos(a - 0.4), y2 - 7 * math.sin(a - 0.4), x2 - 7 * math.cos(a + 0.4), y2 - 7 * math.sin(a + 0.4)], fillColor=GREY, strokeColor=None))

def box(d, x, y, w, h, t1, t2, fill):
    d.add(Rect(x, y, w, h, rx=5, ry=5, fillColor=HexColor(fill), strokeColor=GREY, strokeWidth=1))
    d.add(String(x + w / 2, y + h - 14, t1, fontName='Helvetica-Bold', fontSize=9.5, textAnchor='middle', fillColor=black))
    d.add(String(x + w / 2, y + 7, t2, fontName=F, fontSize=8.3, textAnchor='middle', fillColor=black))

def circuit():
    d = Drawing(345, 210)
    top = [("Overload", "breaker ~40 A", '#e0e0e0'), ("Meter", "kWh", '#e0e0e0'), ("Isolator", "30 A, 2-pole", '#d9e6f5'), ("RCCB", "trips at 35 mA", '#f8d0d0')]
    x = 6
    for i, (a, bb, c) in enumerate(top):
        box(d, x, 150, 76, 40, a, bb, c)
        if i < 3:
            arrow(d, x + 76, 170, x + 86, 170)
        x += 86
    d.add(String(46, 196, 'supplier owns', fontName=F, fontSize=8, textAnchor='middle', fillColor=HexColor('#777777')))
    d.add(String(132, 196, 'supplier owns', fontName=F, fontSize=8, textAnchor='middle', fillColor=HexColor('#777777')))
    arrow(d, 301, 150, 301, 128)
    box(d, 200, 88, 140, 40, "Distribution box", "MCBs: 6 A lights, 13 A sockets", '#fff2b3')
    arrow(d, 240, 88, 120, 58); arrow(d, 300, 88, 290, 58)
    box(d, 40, 18, 150, 40, "Lighting circuit (6 A)", "bulbs + switches in parallel", '#d8f0d0')
    box(d, 210, 18, 130, 40, "Socket circuit (13 A)", "3-pin sockets (ring)", '#d8f0d0')
    d.add(String(20, 120, 'Live: brown', fontName=F, fontSize=9, fillColor=HexColor('#8d5524')))
    d.add(String(20, 106, 'Neutral: blue', fontName=F, fontSize=9, fillColor=HexColor('#1f4e79')))
    d.add(String(20, 92, 'Earth: green', fontName=F, fontSize=9, fillColor=HexColor('#2e7d32')))
    return d

save(circuit(), 'g11c10_circuit')
