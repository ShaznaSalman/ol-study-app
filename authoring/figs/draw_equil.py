# -*- coding: utf-8 -*-
"""Original diagrams for Chapter 12 (Equilibrium of Forces)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs12/"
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

# 1. Two-force equilibrium: hanging object (weight down, tension up)
def two_force():
    d = Drawing(300, 160)
    cx = 150
    d.add(Line(cx, 150, cx, 95, strokeColor=GREY, strokeWidth=1.4))   # string
    d.add(Rect(cx-20, 60, 40, 32, fillColor=HexColor('#cfe0f2'), strokeColor=HexColor('#2f4b8f'), strokeWidth=1))
    arrow(d, cx, 92, cx, 135, BLUE)     # tension up
    d.add(String(cx+10, 120, 'tension T', fontSize=8.5, fillColor=BLUE))
    arrow(d, cx, 60, cx, 22, RED)       # weight down
    d.add(String(cx+10, 34, 'weight W', fontSize=8.5, fillColor=RED))
    d.add(String(cx, 8, 'Equilibrium: T = W (equal, opposite, same line)', fontSize=8.4, textAnchor='middle', fillColor=GREEN))
    return d

# 2. Three parallel forces: swing / ruler (two up, one down)
def three_parallel():
    d = Drawing(320, 150)
    oy = 70
    d.add(Rect(60, oy-4, 200, 8, fillColor=HexColor('#d8b98a'), strokeColor=GREY, strokeWidth=1))  # seat/ruler
    for x in (75, 245):
        arrow(d, x, oy+4, x, oy+46, BLUE)
    d.add(String(75, oy+54, 'F1', fontSize=8.5, textAnchor='middle', fillColor=BLUE))
    d.add(String(245, oy+54, 'F2', fontSize=8.5, textAnchor='middle', fillColor=BLUE))
    arrow(d, 160, oy-4, 160, oy-40, RED)
    d.add(String(172, oy-26, 'weight W', fontSize=8.5, textAnchor='start', fillColor=RED))
    d.add(String(160, 10, 'Three parallel forces:  F1 + F2 = W', fontSize=9.2, textAnchor='middle', fillColor=GREEN))
    return d

# 3. Three non-parallel forces: picture frame
def three_nonparallel():
    d = Drawing(300, 160)
    cx, cy = 150, 70
    # frame
    d.add(Rect(cx-34, cy-24, 68, 48, fillColor=HexColor('#cfe0f2'), strokeColor=HexColor('#2f4b8f'), strokeWidth=1))
    # two strings to a hook
    hook = (cx, 140)
    d.add(Line(cx-30, cy+24, hook[0], hook[1], strokeColor=GREY, strokeWidth=1.2))
    d.add(Line(cx+30, cy+24, hook[0], hook[1], strokeColor=GREY, strokeWidth=1.2))
    d.add(Polygon([cx-4, 140, cx+4, 140, cx, 148], fillColor=GREY, strokeColor=None))  # hook/nail
    arrow(d, cx-30, cy+24, cx-52, cy+54, BLUE); d.add(String(cx-66, cy+52, 'F1', fontSize=8.5, fillColor=BLUE))
    arrow(d, cx+30, cy+24, cx+52, cy+54, BLUE); d.add(String(cx+56, cy+52, 'F2', fontSize=8.5, fillColor=BLUE))
    arrow(d, cx, cy-24, cx, cy-52, RED); d.add(String(cx+10, cy-44, 'W', fontSize=9, fillColor=RED))
    d.add(String(cx, 10, 'Coplanar, non-parallel \u2014 lines meet at a point', fontSize=8.2, textAnchor='middle', fillColor=GREEN))
    return d

save(two_force(), 'eq_two')
save(three_parallel(), 'eq_parallel')
save(three_nonparallel(), 'eq_nonpar')
