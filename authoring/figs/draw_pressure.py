# -*- coding: utf-8 -*-
"""Original diagrams for Chapter 15 (Hydrostatic Pressure)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle, Ellipse
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs15/"
os.makedirs(OUT, exist_ok=True)
BLUE=HexColor('#2f6fb0'); RED=HexColor('#c0352b'); GREY=HexColor('#555555'); GREEN=HexColor('#1f7a3d'); AX=HexColor('#333333'); WATER=HexColor('#bfe0f2'); HG=HexColor('#9aa0a6')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow(d, x1, y1, x2, y2, col, w=2.0, head=7):
    d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=w)); a = math.atan2(y2-y1, x2-x1)
    for s in (0.42, -0.42):
        d.add(Line(x2, y2, x2-head*math.cos(a-s), y2-head*math.sin(a-s), strokeColor=col, strokeWidth=w))

# 1. Pressure increases with depth (bottle with jets)
def depth():
    d = Drawing(320, 180)
    # bottle
    d.add(Rect(50, 30, 70, 130, fillColor=WATER, strokeColor=GREY, strokeWidth=1.2))
    d.add(String(85, 166, 'water', fontSize=8, textAnchor='middle', fillColor=black))
    # three jets, lower = longer/faster
    for (yy, length) in [(140, 35), (95, 70), (50, 110)]:
        d.add(Circle(120, yy, 2, fillColor=GREY, strokeColor=None))
        # jet arc as a descending curve approximated by line
        arrow(d, 122, yy, 122+length, yy-length*0.35, BLUE, w=2)
    d.add(String(230, 150, 'small flow (low P)', fontSize=7.5, fillColor=BLUE))
    d.add(String(250, 95, 'medium', fontSize=7.5, fillColor=BLUE))
    d.add(String(250, 55, 'fast flow (high P)', fontSize=7.5, fillColor=BLUE))
    d.add(String(160, 14, 'Pressure increases with depth:  P = h\u03c1g', fontSize=9, textAnchor='middle', fillColor=GREEN))
    return d

# 2. Hydraulic press / force multiplication
def hydraulic():
    d = Drawing(320, 170)
    # liquid reservoir (U shape)
    d.add(Polygon([40,40, 120,40, 120,90, 200,90, 200,40, 280,40, 280,70, 215,70, 215,110, 105,110, 105,70, 40,70],
                  fillColor=WATER, strokeColor=GREY, strokeWidth=1))
    # small piston (left)
    d.add(Rect(45, 108, 55, 8, fillColor=HexColor('#888888'), strokeColor=None))
    arrow(d, 72, 150, 72, 118, RED, w=2.4, head=8)
    d.add(String(72, 158, '20 N (small area)', fontSize=7.4, textAnchor='middle', fillColor=RED))
    # large piston (right)
    d.add(Rect(205, 108, 70, 8, fillColor=HexColor('#888888'), strokeColor=None))
    arrow(d, 240, 118, 240, 150, GREEN, w=3, head=10)
    d.add(String(240, 158, '400 N (large area)', fontSize=7.4, textAnchor='middle', fillColor=GREEN))
    d.add(String(160, 14, 'Pascal: pressure transmitted \u2192 force multiplied', fontSize=8.4, textAnchor='middle', fillColor=black))
    return d

# 3. Mercury barometer
def barometer():
    d = Drawing(260, 210)
    # dish
    d.add(Rect(40, 20, 120, 18, fillColor=HG, strokeColor=GREY, strokeWidth=1))
    d.add(String(100, 10, 'mercury dish', fontSize=7.5, textAnchor='middle', fillColor=black))
    # tube
    d.add(Rect(92, 28, 16, 160, fillColor=None, strokeColor=GREY, strokeWidth=1.2))
    # mercury column up to 76 (here to y=150)
    d.add(Rect(93, 29, 14, 126, fillColor=HG, strokeColor=None))
    d.add(String(150, 95, '76 cm', fontSize=9, fillColor=black))
    # vacuum above
    d.add(String(150, 165, 'vacuum', fontSize=8, fillColor=RED))
    d.add(Line(109, 155, 148, 165, strokeColor=RED, strokeWidth=0.6))
    # atmospheric arrows on dish
    arrow(d, 55, 50, 55, 40, BLUE, w=1.6, head=5); arrow(d, 145, 50, 145, 40, BLUE, w=1.6, head=5)
    d.add(String(130, 54, 'atmospheric pressure', fontSize=7, textAnchor='middle', fillColor=BLUE))
    d.add(String(130, 198, 'Mercury barometer (76 cm Hg at sea level)', fontSize=7.8, textAnchor='middle', fillColor=black))
    return d

# 4. Upthrust / floatation
def upthrust():
    d = Drawing(300, 170)
    # beaker with water
    d.add(Rect(60, 20, 180, 110, fillColor=WATER, strokeColor=GREY, strokeWidth=1.2))
    d.add(Line(60, 130, 60, 20, strokeColor=GREY, strokeWidth=1.2)); d.add(Line(240,130,240,20,strokeColor=GREY,strokeWidth=1.2))
    # object submerged
    d.add(Rect(130, 55, 40, 40, fillColor=HexColor('#cfe0f2'), strokeColor=HexColor('#2f4b8f'), strokeWidth=1))
    arrow(d, 150, 55, 150, 20, RED, w=2.4)      # weight down
    d.add(String(150, 12, 'weight W', fontSize=8, textAnchor='middle', fillColor=RED))
    arrow(d, 150, 95, 150, 135, GREEN, w=2.4)   # upthrust up
    d.add(String(150, 142, 'upthrust U', fontSize=8, textAnchor='middle', fillColor=GREEN))
    d.add(String(150, 158, "Archimedes: U = weight of displaced fluid", fontSize=8.2, textAnchor='middle', fillColor=black))
    return d

save(depth(), 'pr_depth')
save(hydraulic(), 'pr_hydraulic')
save(barometer(), 'pr_barometer')
save(upthrust(), 'pr_upthrust')
