# -*- coding: utf-8 -*-
"""Original diagrams for Chapter 18 (Work, Energy and Power)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs18/"
os.makedirs(OUT, exist_ok=True)
RED=HexColor('#c0352b'); BLUE=HexColor('#2f6fb0'); GREEN=HexColor('#1f7a3d'); GREY=HexColor('#555555'); AX=HexColor('#333333'); BOX=HexColor('#cfe0f2'); EDGE=HexColor('#2f4b8f')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow(d, x1, y1, x2, y2, col, w=2.4, head=9):
    d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=w)); a=math.atan2(y2-y1,x2-x1)
    for s in (0.42,-0.42):
        d.add(Line(x2,y2,x2-head*math.cos(a-s),y2-head*math.sin(a-s),strokeColor=col,strokeWidth=w))

# 1. Work = force x distance
def work():
    d = Drawing(340, 150)
    d.add(Line(20, 55, 320, 55, strokeColor=HexColor('#8a6d3b'), strokeWidth=1.6))
    for x in range(26, 320, 16):
        d.add(Line(x, 55, x-5, 49, strokeColor=HexColor('#8a6d3b'), strokeWidth=0.8))
    d.add(Rect(70, 56, 56, 40, fillColor=BOX, strokeColor=EDGE, strokeWidth=1.2))
    arrow(d, 126, 76, 210, 76, RED)
    d.add(String(170, 82, 'force F', fontSize=9, textAnchor='middle', fillColor=RED))
    # distance marker
    d.add(Line(98, 40, 250, 40, strokeColor=AX, strokeWidth=0.8, strokeDashArray=[3,2]))
    d.add(Polygon([250,40,244,43,244,37], fillColor=AX))
    d.add(String(174, 30, 'distance d', fontSize=8.5, textAnchor='middle', fillColor=AX))
    # ghost moved box
    d.add(Rect(194, 56, 56, 40, fillColor=None, strokeColor=HexColor('#9aa6b2'), strokeWidth=0.8, strokeDashArray=[3,2]))
    d.add(String(170, 14, 'Work = F \u00d7 d   (joule, J)', fontSize=10, textAnchor='middle', fillColor=GREEN))
    return d

# 2. KE <-> PE transformation (pendulum/swing)
def energy_swing():
    d = Drawing(340, 200)
    # pivot
    px, py = 170, 185
    d.add(Line(110, py, 230, py, strokeColor=GREY, strokeWidth=2))  # support
    d.add(Circle(px, py, 3, fillColor=GREY, strokeColor=None))
    # arc
    import math
    for ang in range(-60, 61, 3):
        a=math.radians(ang)
        x=px+110*math.sin(a); y=py-110*math.cos(a)
        d.add(Circle(x,y,0.6, fillColor=HexColor('#cccccc'), strokeColor=None))
    # left high (B) - max PE
    aB=math.radians(-55); xB=px+110*math.sin(aB); yB=py-110*math.cos(aB)
    d.add(Line(px,py,xB,yB,strokeColor=GREY,strokeWidth=1))
    d.add(Circle(xB,yB,9, fillColor=BLUE, strokeColor=None))
    d.add(String(xB-16, yB+4, 'B', fontSize=9, fillColor=black))
    d.add(String(xB-50, yB-6, 'max PE', fontSize=8, fillColor=BLUE))
    d.add(String(xB-50, yB-18, 'KE = 0', fontSize=8, fillColor=BLUE))
    # bottom (A) - max KE
    xA=px; yA=py-110
    d.add(Circle(xA,yA,9, fillColor=RED, strokeColor=None))
    d.add(String(xA+12, yA+2, 'A', fontSize=9, fillColor=black))
    d.add(String(xA+22, yA+2, 'max KE, min PE', fontSize=8, fillColor=RED))
    # right high
    aC=math.radians(55); xC=px+110*math.sin(aC); yC=py-110*math.cos(aC)
    d.add(Circle(xC,yC,7, fillColor=HexColor('#9fc0e8'), strokeColor=None))
    d.add(String(170, 14, 'Swing: KE \u2194 PE  (energy is transformed, not lost)', fontSize=8.6, textAnchor='middle', fillColor=GREEN))
    return d

save(work(), 'en_work')
save(energy_swing(), 'en_swing')
