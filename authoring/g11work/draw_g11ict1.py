# -*- coding: utf-8 -*-
"""Original diagrams for G11 ICT Lesson 1 (Programming)."""
import os
from reportlab.graphics.shapes import Drawing, Line, String, Rect, Polygon, Ellipse
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11ict1') + '/'
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica'; FILL = HexColor('#e3eef9'); ST = HexColor('#1f4e79')

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def lab(d, x, y, t, s=9):
    d.add(String(x, y, t, fontName=F, fontSize=s, textAnchor='middle', fillColor=black))

def symbols():
    d = Drawing(345, 120)
    # terminal
    d.add(Rect(10, 70, 70, 26, rx=13, ry=13, fillColor=FILL, strokeColor=ST, strokeWidth=1.2)); lab(d, 45, 54, 'Start / End')
    # input/output parallelogram
    d.add(Polygon([100, 70, 160, 70, 172, 96, 112, 96], fillColor=FILL, strokeColor=ST, strokeWidth=1.2)); lab(d, 136, 54, 'Input / Output')
    # process
    d.add(Rect(190, 70, 64, 26, fillColor=FILL, strokeColor=ST, strokeWidth=1.2)); lab(d, 222, 54, 'Process')
    # decision
    d.add(Polygon([300, 64, 334, 83, 300, 102, 266, 83], fillColor=FILL, strokeColor=ST, strokeWidth=1.2)); lab(d, 300, 50, 'Decision')
    # flow line + connector
    d.add(Line(60, 20, 120, 20, strokeColor=ST, strokeWidth=1.4)); d.add(Polygon([120, 20, 112, 24, 112, 16], fillColor=ST, strokeColor=None))
    lab(d, 90, 6, 'Flow line')
    d.add(Ellipse(230, 20, 10, 10, fillColor=FILL, strokeColor=ST, strokeWidth=1.2)); lab(d, 230, 2, 'Connector')
    return d

def loop_chart():
    d = Drawing(345, 250)
    cx = 120
    def box(y, t, kind='p'):
        if kind == 't':
            d.add(Rect(cx - 40, y, 80, 22, rx=11, ry=11, fillColor=FILL, strokeColor=ST, strokeWidth=1.1))
        elif kind == 'io':
            d.add(Polygon([cx - 50, y, cx + 40, y, cx + 50, y + 22, cx - 40, y + 22], fillColor=FILL, strokeColor=ST, strokeWidth=1.1))
        else:
            d.add(Rect(cx - 55, y, 110, 22, fillColor=FILL, strokeColor=ST, strokeWidth=1.1))
        lab(d, cx, y + 7.5, t, 8.5)
    def arrow(y1, y2):
        d.add(Line(cx, y1, cx, y2, strokeColor=ST, strokeWidth=1.1)); d.add(Polygon([cx, y2, cx - 3.5, y2 + 6, cx + 3.5, y2 + 6], fillColor=ST, strokeColor=None))
    box(225, 'Start', 't'); arrow(225, 208)
    box(186, 'Total = 0, n = 1'); arrow(186, 168)
    d.add(Polygon([cx, 128, cx + 45, 148, cx, 168, cx - 45, 148], fillColor=FILL, strokeColor=ST, strokeWidth=1.1)); lab(d, cx, 145, 'n <= 10 ?', 8.5)
    arrow(128, 112); lab(d, cx + 10, 116, 'Yes', 8)
    box(90, 'Read Number', 'io'); arrow(90, 74)
    box(52, 'Total = Total + Number'); arrow(52, 36)
    box(14, 'n = n + 1')
    # loop back
    d.add(Line(cx - 55, 25, cx - 80, 25, strokeColor=ST, strokeWidth=1.1)); d.add(Line(cx - 80, 25, cx - 80, 148, strokeColor=ST, strokeWidth=1.1))
    d.add(Line(cx - 80, 148, cx - 45, 148, strokeColor=ST, strokeWidth=1.1)); d.add(Polygon([cx - 45, 148, cx - 51, 151.5, cx - 51, 144.5], fillColor=ST, strokeColor=None))
    # No branch
    d.add(Line(cx + 45, 148, cx + 110, 148, strokeColor=ST, strokeWidth=1.1)); lab(d, cx + 62, 152, 'No', 8)
    d.add(Line(cx + 110, 148, cx + 110, 120, strokeColor=ST, strokeWidth=1.1))
    d.add(Polygon([cx + 60, 98, cx + 150, 98, cx + 160, 120, cx + 70, 120], fillColor=FILL, strokeColor=ST, strokeWidth=1.1)); lab(d, cx + 110, 105, 'Display Total', 8.5)
    d.add(Line(cx + 110, 98, cx + 110, 80, strokeColor=ST, strokeWidth=1.1))
    d.add(Rect(cx + 75, 58, 70, 22, rx=11, ry=11, fillColor=FILL, strokeColor=ST, strokeWidth=1.1)); lab(d, cx + 110, 65.5, 'End', 8.5)
    return d

save(symbols(), 'ict1_symbols'); save(loop_chart(), 'ict1_loop')
