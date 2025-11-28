# -*- coding: utf-8 -*-
"""Original diagrams for Chapter 11 (Turning Effect of a Force)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs11/"
os.makedirs(OUT, exist_ok=True)
BLUE = HexColor('#1f6fd6'); RED = HexColor('#c0352b'); GREY = HexColor('#555555'); GREEN = HexColor('#1f7a3d'); AX = HexColor('#333333')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow(d, x1, y1, x2, y2, col, w=2.4, head=9):
    d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=w)); a = math.atan2(y2-y1, x2-x1)
    for s in (0.42, -0.42):
        d.add(Line(x2, y2, x2-head*math.cos(a-s), y2-head*math.sin(a-s), strokeColor=col, strokeWidth=w))

# 1. Moment = force x perpendicular distance
def moment():
    d = Drawing(340, 150)
    oy = 70
    d.add(Rect(40, oy-5, 240, 10, fillColor=HexColor('#d8b98a'), strokeColor=GREY, strokeWidth=1))  # bar
    d.add(Circle(50, oy, 5, fillColor=GREY, strokeColor=None))   # pivot
    d.add(String(50, oy-20, 'axis O', fontSize=8, textAnchor='middle', fillColor=black))
    # perpendicular distance marker
    d.add(Line(50, oy+22, 260, oy+22, strokeColor=AX, strokeWidth=0.8, strokeDashArray=[3,2]))
    d.add(String(155, oy+27, 'perpendicular distance d', fontSize=8, textAnchor='middle', fillColor=AX))
    arrow(d, 260, oy-8, 260, oy-45, RED)   # force down at far end
    d.add(String(260, oy-57, 'force F', fontSize=8.5, textAnchor='middle', fillColor=RED))
    d.add(String(170, 18, 'Moment = F \u00d7 d   (unit: N m)', fontSize=10, textAnchor='middle', fillColor=GREEN))
    return d

# 2. Principle of moments - balanced rod
def balance():
    d = Drawing(340, 150)
    oy = 80
    d.add(Rect(45, oy-4, 250, 8, fillColor=HexColor('#d8b98a'), strokeColor=GREY, strokeWidth=1))
    # pivot triangle in centre
    cx = 170
    d.add(Polygon([cx-10, oy-28, cx+10, oy-28, cx, oy-4], fillColor=GREY, strokeColor=None))
    d.add(String(cx, oy-40, 'pivot', fontSize=7.5, textAnchor='middle', fillColor=black))
    # left weight
    arrow(d, 95, oy-4, 95, oy-40, BLUE)
    d.add(String(95, oy-52, 'W1', fontSize=8.5, textAnchor='middle', fillColor=BLUE))
    d.add(Line(95, oy+4, 95, oy+26, strokeColor=AX, strokeWidth=0.7, strokeDashArray=[2,2]))
    d.add(Line(cx, oy+16, 95, oy+16, strokeColor=AX, strokeWidth=0.7)); d.add(String(132, oy+20, 'd1', fontSize=8, fillColor=AX))
    # right weight
    arrow(d, 250, oy-4, 250, oy-40, RED)
    d.add(String(250, oy-52, 'W2', fontSize=8.5, textAnchor='middle', fillColor=RED))
    d.add(Line(250, oy+4, 250, oy+26, strokeColor=AX, strokeWidth=0.7, strokeDashArray=[2,2]))
    d.add(Line(cx, oy+16, 250, oy+16, strokeColor=AX, strokeWidth=0.7)); d.add(String(210, oy+20, 'd2', fontSize=8, fillColor=AX))
    d.add(String(170, 16, 'Balanced when  W1 \u00d7 d1 = W2 \u00d7 d2', fontSize=9.5, textAnchor='middle', fillColor=GREEN))
    return d

# 3. Couple of forces
def couple():
    d = Drawing(320, 140)
    cy = 75
    d.add(Rect(50, cy-4, 220, 8, fillColor=HexColor('#d8b98a'), strokeColor=GREY, strokeWidth=1))
    d.add(Circle(160, cy, 5, fillColor=GREY, strokeColor=None))
    d.add(String(160, cy-20, 'centre', fontSize=7.5, textAnchor='middle', fillColor=black))
    arrow(d, 55, cy+6, 55, cy+42, RED)      # up at left
    arrow(d, 265, cy-6, 265, cy-42, RED)    # down at right
    d.add(String(55, cy+50, 'F', fontSize=9, textAnchor='middle', fillColor=RED))
    d.add(String(265, cy-52, 'F', fontSize=9, textAnchor='middle', fillColor=RED))
    d.add(Line(55, cy-30, 265, cy-30, strokeColor=AX, strokeWidth=0.7, strokeDashArray=[3,2]))
    d.add(String(160, cy-42, 'distance d between the lines', fontSize=7.6, textAnchor='middle', fillColor=AX))
    d.add(String(160, 14, 'Couple: two equal opposite forces \u2192 moment = F \u00d7 d', fontSize=8.6, textAnchor='middle', fillColor=GREEN))
    return d

save(moment(), 'mo_moment')
save(balance(), 'mo_balance')
save(couple(), 'mo_couple')
