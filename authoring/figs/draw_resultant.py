# -*- coding: utf-8 -*-
"""Original force diagrams for Chapter 9 (Resultant Force)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs9/"
os.makedirs(OUT, exist_ok=True)
BOX = HexColor('#cfe0f2'); EDGE = HexColor('#2f4b8f'); RED = HexColor('#c0352b')
BLUE = HexColor('#1f6fd6'); GREEN = HexColor('#1f7a3d'); AX = HexColor('#333333'); GREY = HexColor('#555555')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow(d, x1, y1, x2, y2, col, w=2.6, head=9):
    d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=w)); a = math.atan2(y2-y1, x2-x1)
    for s in (0.42, -0.42):
        d.add(Line(x2, y2, x2-head*math.cos(a-s), y2-head*math.sin(a-s), strokeColor=col, strokeWidth=w))

def block(d, x, y, w=70, h=40):
    d.add(Rect(x, y, w, h, fillColor=BOX, strokeColor=EDGE, strokeWidth=1.2))

# 1. Collinear, same direction: resultant = sum
def same_dir():
    d = Drawing(360, 150)
    block(d, 90, 70)
    arrow(d, 160, 100, 250, 100, BLUE); d.add(String(205, 106, '8 N', fontSize=9, textAnchor='middle', fillColor=BLUE))
    arrow(d, 160, 80, 230, 80, BLUE);  d.add(String(195, 66, '6 N', fontSize=9, textAnchor='middle', fillColor=BLUE))
    d.add(String(90, 48, 'Same line, same direction', fontSize=8.5, fillColor=GREY))
    arrow(d, 100, 25, 230, 25, RED, w=3, head=11)
    d.add(String(165, 11, 'Resultant = 8 + 6 = 14 N', fontSize=9.5, textAnchor='middle', fillColor=RED))
    return d

# 2. Collinear, opposite directions: resultant = difference
def opp_dir():
    d = Drawing(360, 150)
    block(d, 140, 72)
    arrow(d, 140, 92, 55, 92, BLUE);  d.add(String(95, 98, '2 N', fontSize=9, textAnchor='middle', fillColor=BLUE))
    arrow(d, 210, 92, 300, 92, BLUE); d.add(String(258, 98, '5 N', fontSize=9, textAnchor='middle', fillColor=BLUE))
    d.add(String(120, 50, 'Same line, opposite directions', fontSize=8.5, fillColor=GREY))
    arrow(d, 175, 25, 275, 25, RED, w=3, head=11)
    d.add(String(175, 11, 'Resultant = 5 \u2212 2 = 3 N (towards the 5 N)', fontSize=9.2, textAnchor='middle', fillColor=RED))
    return d

# 3. Parallel forces, same direction: resultant = sum
def parallel():
    d = Drawing(360, 160)
    d.add(Rect(120, 55, 60, 70, fillColor=BOX, strokeColor=EDGE, strokeWidth=1.2))  # a tall object
    arrow(d, 180, 112, 270, 112, BLUE); d.add(String(228, 118, '150 N', fontSize=9, textAnchor='middle', fillColor=BLUE))
    arrow(d, 180, 70, 270, 70, BLUE);   d.add(String(228, 56, '200 N', fontSize=9, textAnchor='middle', fillColor=BLUE))
    d.add(String(70, 36, 'Parallel lines, same direction', fontSize=8.5, fillColor=GREY))
    arrow(d, 150, 22, 290, 22, RED, w=3, head=11)
    d.add(String(150, 8, 'Resultant = 150 + 200 = 350 N', fontSize=9.5, textAnchor='middle', fillColor=RED))
    return d

save(same_dir(), 'rf_same')
save(opp_dir(), 'rf_opp')
save(parallel(), 'rf_parallel')
