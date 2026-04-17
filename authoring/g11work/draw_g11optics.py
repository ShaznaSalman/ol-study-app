# -*- coding: utf-8 -*-
"""Original diagrams for G11 Science Ch5 (Geometrical Optics)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Ellipse
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/Shazna Salman/OneDrive/Desktop/OL classes/ol-app/authoring/g11work/figs/figs_g11c5/"
os.makedirs(OUT, exist_ok=True)
GREY = HexColor('#555555'); RAY = HexColor('#c0352b'); OBJ = HexColor('#1f4e79'); IMG = HexColor('#2e7d32')
F = 'Helvetica'

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def ray(d, pts, col=RAY, dash=None):
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=1.3, strokeDashArray=dash))
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2; a = math.atan2(y2 - y1, x2 - x1)
    for s in (0.45, -0.45):
        d.add(Line(mx, my, mx - 6 * math.cos(a - s), my - 6 * math.sin(a - s), strokeColor=col, strokeWidth=1.3))

def arrow_obj(d, x, y0, h, col, label):
    d.add(Line(x, y0, x, y0 + h, strokeColor=col, strokeWidth=2.2))
    sgn = 1 if h > 0 else -1
    d.add(Polygon([x, y0 + h, x - 4, y0 + h - 7 * sgn, x + 4, y0 + h - 7 * sgn], fillColor=col, strokeColor=None))
    d.add(String(x, y0 + h + (6 if h > 0 else -14), label, fontName=F, fontSize=10, textAnchor='middle', fillColor=col))

def convex_lens():
    # object beyond 2F: f = 50 px. object at u = 130, h = 40 -> v = uf/(u-f) = 81.25, image h = -25
    d = Drawing(360, 180)
    ax = 90; cx = 180; f = 50
    d.add(Line(10, ax, 350, ax, strokeColor=GREY, strokeWidth=0.8))
    d.add(Ellipse(cx, ax, 7, 70, fillColor=HexColor('#d9ecf7'), strokeColor=GREY, strokeWidth=1.1))
    for k, lab in ((-2, '2F'), (-1, 'F'), (1, 'F'), (2, '2F')):
        x = cx + k * f; d.add(Line(x, ax - 3, x, ax + 3, strokeColor=black, strokeWidth=1))
        d.add(String(x, ax - 15, lab, fontName=F, fontSize=10, textAnchor='middle', fillColor=black))
    u, h = 130, 40; v = u * f / (u - f); hi = -h * v / u
    ox, ix = cx - u, cx + v
    arrow_obj(d, ox, ax, h, OBJ, 'object')
    ray(d, [(ox, ax + h), (cx, ax + h), (ix, ax + hi)])
    ray(d, [(ox, ax + h), (cx, ax), (ix, ax + hi)])
    arrow_obj(d, ix, ax, hi, IMG, 'image')
    d.add(String(180, 165, 'Convex lens, object beyond 2F: image real, inverted, smaller, between F and 2F',
                 fontName=F, fontSize=9.5, textAnchor='middle', fillColor=black))
    return d

def concave_mirror():
    # object between F and C. mirror at x=300 facing left. f = 60. object u=90, h=30 -> v=180, image h=-60
    d = Drawing(360, 205)
    ax = 100; px = 320; f = 60
    d.add(Line(10, ax, 340, ax, strokeColor=GREY, strokeWidth=0.8))
    pts = []
    R = 2 * f
    for t in range(-40, 41, 2):
        a = math.radians(t); pts.append((px - R + R * math.cos(a), ax + R * math.sin(a)))
    for p1, p2 in zip(pts, pts[1:]):
        d.add(Line(p1[0], p1[1], p2[0], p2[1], strokeColor=GREY, strokeWidth=2.2))
    for x, lab in ((px - f, 'F'), (px - 2 * f, 'C')):
        d.add(Line(x, ax - 3, x, ax + 3, strokeColor=black, strokeWidth=1))
        d.add(String(x, ax - 15, lab, fontName=F, fontSize=10, textAnchor='middle', fillColor=black))
    d.add(String(px + 8, ax - 4, 'P', fontName=F, fontSize=10, fillColor=black))
    u, h = 90, 30; v = u * f / (u - f); hi = -h * v / u
    ox, ix = px - u, px - v
    arrow_obj(d, ox, ax, h, OBJ, 'object')
    ray(d, [(ox, ax + h), (px - 2, ax + h), (ix, ax + hi)])
    ray(d, [(ox, ax + h), (px - f, ax), (px - 4, ax - 2 * h * 0 - (h * f / (u - f))), (ix, ax + hi)])
    arrow_obj(d, ix, ax, hi, IMG, 'image')
    d.add(String(170, 193, 'Concave mirror, object between F and C: image real, inverted, larger, beyond C',
                 fontName=F, fontSize=9.5, textAnchor='middle', fillColor=black))
    return d

def glass_block():
    d = Drawing(345, 200)
    d.add(Rect(70, 50, 160, 90, fillColor=HexColor('#d9ecf7'), strokeColor=GREY, strokeWidth=1.2))
    bx, by = 120, 140
    d.add(Line(bx, 190, bx, 100, strokeColor=GREY, strokeWidth=0.8, strokeDashArray=[3, 2]))
    i = math.radians(40); r = math.asin(math.sin(i) / 1.5)
    ax0 = bx - 50 * math.tan(i); ray(d, [(ax0, by + 50), (bx, by)])
    cx_ = bx + 90 * math.tan(r); ray(d, [(bx, by), (cx_, 50)])
    d.add(Line(cx_, 90, cx_, 5, strokeColor=GREY, strokeWidth=0.8, strokeDashArray=[3, 2]))
    ray(d, [(cx_, 50), (cx_ + 45 * math.tan(i), 5)])
    d.add(String(bx - 22, 160, 'i', fontName=F, fontSize=11, fillColor=black))
    d.add(String(bx + 6, 118, 'r', fontName=F, fontSize=11, fillColor=black))
    d.add(String(150, 92, 'glass (denser)', fontName=F, fontSize=10, textAnchor='middle', fillColor=black))
    d.add(String(20, 170, 'air', fontName=F, fontSize=10, fillColor=black)); d.add(String(20, 20, 'air', fontName=F, fontSize=10, fillColor=black))
    d.add(String(250, 120, 'bends towards', fontName=F, fontSize=9.5, fillColor=RAY)); d.add(String(250, 108, 'the normal', fontName=F, fontSize=9.5, fillColor=RAY))
    d.add(String(232, 30, 'emergent ray', fontName=F, fontSize=9.5, fillColor=RAY)); d.add(String(232, 18, 'parallel to incident', fontName=F, fontSize=9.5, fillColor=RAY))
    return d

save(convex_lens(), 'g11c5_lens'); save(concave_mirror(), 'g11c5_mirror'); save(glass_block(), 'g11c5_block')
