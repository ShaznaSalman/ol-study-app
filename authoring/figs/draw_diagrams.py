# -*- coding: utf-8 -*-
"""Original concept diagrams for Chapter 2 (distance vs displacement etc.)."""
import os
from reportlab.graphics.shapes import Drawing, Line, Polygon, String, Circle, PolyLine
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs2/"
os.makedirs(OUT, exist_ok=True)
RED = HexColor('#c0352b'); BLUE = HexColor('#1f6fd6'); GREY = HexColor('#555555')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def _arrow(d, x1, y1, x2, y2, col, w=2):
    import math
    d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=w))
    ang = math.atan2(y2-y1, x2-x1); L = 7
    for s in (0.5, -0.5):
        d.add(Line(x2, y2, x2-L*math.cos(ang-s), y2-L*math.sin(ang-s), strokeColor=col, strokeWidth=w))

def _dot(d, x, y, label, dx=0, dy=-10):
    d.add(Circle(x, y, 3, fillColor=black, strokeColor=None))
    d.add(String(x+dx, y+dy, label, fontSize=9, fillColor=black, textAnchor='middle'))

# 1. Distance vs Displacement: winding path + straight arrow
def dist_vs_disp():
    d = Drawing(260, 140)
    ax, ay, bx, by = 25, 95, 235, 45
    d.add(PolyLine([ax,ay, 60,120, 110,60, 150,118, 190,55, bx,by],
                   strokeColor=RED, strokeWidth=2))
    _arrow(d, ax, ay, bx, by, BLUE, 2)
    _dot(d, ax, ay, 'A', 0, 10)
    _dot(d, bx, by, 'B', 0, 10)
    d.add(String(120, 15, 'red wavy line = distance (path walked)', fontSize=7.5, fillColor=RED, textAnchor='middle'))
    d.add(String(150, 72, 'blue arrow = displacement', fontSize=7.5, fillColor=BLUE, textAnchor='middle'))
    return d

# 2. 40 m East + 30 m North -> 50 m displacement (3-4-5 triangle)
def right_triangle():
    d = Drawing(230, 150)
    ax, ay = 35, 35; bx, by = 185, 35; cx, cy = 185, 120
    d.add(Line(ax, ay, bx, by, strokeColor=GREY, strokeWidth=2))   # east
    d.add(Line(bx, by, cx, cy, strokeColor=GREY, strokeWidth=2))   # north
    _arrow(d, ax, ay, cx, cy, RED, 2)                              # displacement
    d.add(Polygon([bx-10, by, bx-10, by+10, bx, by+10], fillColor=None, strokeColor=GREY))  # right angle
    _dot(d, ax, ay, 'A', -8, -2); _dot(d, bx, by, 'B', 8, -2); _dot(d, cx, cy, 'C', 10, 2)
    d.add(String((ax+bx)/2, ay-12, '40 m (East)', fontSize=8, fillColor=black, textAnchor='middle'))
    d.add(String(bx+12, (by+cy)/2, '30 m', fontSize=8, fillColor=black, textAnchor='start'))
    d.add(String(bx+12, (by+cy)/2-11, '(North)', fontSize=8, fillColor=black, textAnchor='start'))
    d.add(String((ax+cx)/2-16, (ay+cy)/2+6, '50 m', fontSize=9, fillColor=RED, textAnchor='middle'))
    return d

# 3. Forward 60 m then back 40 m -> net 20 m
def fwd_back():
    d = Drawing(260, 120)
    y = 70; ax = 25; bx = 225; cx = ax + (bx-ax)*20/60.0 + 70  # scale: 60m->200px
    # actually: 1 m = 200/60 px; 60 m -> B at 225; back 40 m -> C
    scale = (225-25)/60.0
    bx = 25 + 60*scale; cx = 25 + 20*scale
    _arrow(d, ax, y, bx, y, BLUE, 2)                       # 60 m forward
    _arrow(d, bx, y-16, cx, y-16, RED, 2)                  # 40 m back
    _dot(d, ax, y, 'A', 0, 12); _dot(d, bx, y, 'B', 0, 12)
    d.add(Circle(cx, y, 3, fillColor=black, strokeColor=None)); d.add(String(cx, y+12, 'C', fontSize=9, fillColor=black, textAnchor='middle'))
    d.add(String((ax+bx)/2, y+20, '60 m forward', fontSize=8, fillColor=BLUE, textAnchor='middle'))
    d.add(String((bx+cx)/2, y-30, '40 m back', fontSize=8, fillColor=RED, textAnchor='middle'))
    d.add(String(130, 18, 'net displacement A\u2192C = 60 \u2212 40 = 20 m', fontSize=8, fillColor=black, textAnchor='middle'))
    return d

save(dist_vs_disp(), 'd_dist_disp')
save(right_triangle(), 'd_triangle')
save(fwd_back(), 'd_fwdback')
