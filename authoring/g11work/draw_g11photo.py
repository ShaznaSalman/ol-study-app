# -*- coding: utf-8 -*-
"""Original diagrams for G11 Science Ch2 (Photosynthesis)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle, Ellipse
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs_g11c2/"
os.makedirs(OUT, exist_ok=True)
GREEN=HexColor('#1f7a3d'); BLUE=HexColor('#2f6fb0'); GREY=HexColor('#555555'); ORANGE=HexColor('#b5651d'); YEL=HexColor('#e2a93b'); RED=HexColor('#c0352b')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow(d, x1, y1, x2, y2, col, w=2, head=7):
    d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=w)); a=math.atan2(y2-y1,x2-x1)
    for s in (0.4,-0.4):
        d.add(Line(x2,y2,x2-head*math.cos(a-s),y2-head*math.sin(a-s),strokeColor=col,strokeWidth=w))

def overview():
    d = Drawing(360, 180)
    # leaf
    d.add(Ellipse(180, 95, 60, 34, fillColor=HexColor('#cde3cd'), strokeColor=GREEN, strokeWidth=1.4))
    d.add(String(180, 100, 'LEAF', fontSize=10, textAnchor='middle', fillColor=GREEN))
    d.add(String(180, 86, '(chloroplasts)', fontSize=7, textAnchor='middle', fillColor=GREEN))
    # inputs
    arrow(d, 40, 150, 120, 120, YEL); d.add(String(60, 155, 'light energy', fontSize=8, fillColor=ORANGE))
    arrow(d, 40, 95, 118, 95, BLUE); d.add(String(28, 108, 'CO2', fontSize=8.5, textAnchor='middle', fillColor=BLUE))
    arrow(d, 60, 30, 130, 72, BLUE); d.add(String(55, 22, 'water (via xylem)', fontSize=7.6, textAnchor='middle', fillColor=BLUE))
    # outputs
    arrow(d, 240, 120, 320, 150, GREEN); d.add(String(300, 155, 'oxygen', fontSize=8, textAnchor='middle', fillColor=GREEN))
    arrow(d, 240, 80, 320, 50, GREEN); d.add(String(300, 40, 'glucose \u2192 starch', fontSize=7.6, textAnchor='middle', fillColor=GREEN))
    d.add(String(180, 10, '6CO2 + 6H2O \u2192 (light, chlorophyll) \u2192 C6H12O6 + 6O2', fontSize=8, textAnchor='middle', fillColor=black))
    return d

def starch_test():
    d = Drawing(300, 180)
    # tripod + flame + beaker water bath
    d.add(Line(70, 40, 230, 40, strokeColor=GREY, strokeWidth=1.4))
    d.add(Line(80, 40, 72, 18, strokeColor=GREY, strokeWidth=1.2)); d.add(Line(220, 40, 228, 18, strokeColor=GREY, strokeWidth=1.2))
    # flame
    d.add(Polygon([142, 18, 158, 18, 150, 36], fillColor=HexColor('#f08a24'), strokeColor=None))
    # beaker (water bath)
    d.add(Rect(90, 42, 120, 60, fillColor=HexColor('#bfe0f2'), strokeColor=GREY, strokeWidth=1.2))
    d.add(String(150, 46, 'water (water bath)', fontSize=7, textAnchor='middle', fillColor=black))
    # boiling tube with alcohol + leaf
    d.add(Rect(135, 70, 30, 90, rx=6, ry=6, fillColor=HexColor('#cfe0cf'), strokeColor=GREY, strokeWidth=1))
    d.add(String(150, 150, 'alcohol', fontSize=6.6, textAnchor='middle', fillColor=GREEN))
    d.add(String(150, 110, 'leaf', fontSize=6.6, textAnchor='middle', fillColor=black))
    d.add(String(150, 10, 'Starch test: boil leaf in alcohol (water bath) \u2192 iodine', fontSize=7.6, textAnchor='middle', fillColor=black))
    return d

save(overview(), 'g11c2_overview')
save(starch_test(), 'g11c2_starch')
