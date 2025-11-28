# -*- coding: utf-8 -*-
"""Original diagrams for Chapter 14 (Reproduction)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle, Ellipse
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs14/"
os.makedirs(OUT, exist_ok=True)
GREEN=HexColor('#1f7a3d'); PINK=HexColor('#d46a9f'); YEL=HexColor('#e2a93b'); GREY=HexColor('#555555'); BLUE=HexColor('#2f6fb0'); RED=HexColor('#c0352b'); BROWN=HexColor('#8a5a2b')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def lab(d, x, y, t, col=black, fs=7.6, anc='start'):
    d.add(String(x, y, t, fontSize=fs, textAnchor=anc, fillColor=col))

# 1. Longitudinal section of a flower
def flower():
    d = Drawing(360, 250)
    cx = 150
    # pedicel + receptacle
    d.add(Line(cx, 10, cx, 55, strokeColor=GREEN, strokeWidth=3))
    lab(d, cx-4, 20, 'pedicel', GREEN, 7.4, 'end')
    d.add(Polygon([cx-16, 55, cx+16, 55, cx+10, 68, cx-10, 68], fillColor=GREEN, strokeColor=None))
    lab(d, cx-22, 58, 'receptacle', GREEN, 7.2, 'end')
    # sepals (calyx) - green, outer, pointing out-down
    for s in (-1, 1):
        d.add(Polygon([cx, 66, cx+s*40, 60, cx+s*20, 82], fillColor=HexColor('#3f8f4f'), strokeColor=None))
    lab(d, cx+42, 60, 'sepal (calyx)', GREEN, 7.2)
    # petals (corolla) - pink, large
    for s in (-1, 1):
        d.add(Polygon([cx, 70, cx+s*70, 120, cx+s*44, 170], fillColor=HexColor('#eab6d0'), strokeColor=PINK))
    lab(d, cx+74, 120, 'petal (corolla)', PINK, 7.2)
    # stamen (androecium): filament + anther (one each side)
    for s in (-1, 1):
        fx = cx + s*26
        d.add(Line(cx+s*8, 78, fx, 150, strokeColor=YEL, strokeWidth=1.6))  # filament
        d.add(Ellipse(fx, 156, 6, 9, fillColor=YEL, strokeColor=None))      # anther
    lab(d, cx+40, 160, 'anther', YEL, 7.2); lab(d, cx+40, 150, '+ filament', YEL, 6.6)
    lab(d, cx-44, 165, 'stamen', YEL, 7.2, 'end')
    # pistil (gynoecium) centre
    d.add(Polygon([cx-12, 78, cx+12, 78, cx+8, 120, cx-8, 120], fillColor=HexColor('#cde3cd'), strokeColor=GREEN))  # ovary
    d.add(Circle(cx-5, 100, 2.2, fillColor=GREEN, strokeColor=None))
    d.add(Circle(cx+5, 100, 2.2, fillColor=GREEN, strokeColor=None))  # ovules
    lab(d, cx-16, 96, 'ovary', GREEN, 7, 'end'); lab(d,cx-16,88,'(ovules)',GREEN,6.2,'end')
    d.add(Line(cx, 120, cx, 185, strokeColor=GREEN, strokeWidth=2))   # style
    lab(d, cx+6, 150, 'style', GREEN, 7.2)
    d.add(Ellipse(cx, 190, 9, 5, fillColor=HexColor('#7a9f3d'), strokeColor=None))  # stigma
    lab(d, cx+14, 190, 'stigma', GREEN, 7.2)
    lab(d, cx, 234, 'Longitudinal section of a flower', black, 8.4, 'middle')
    return d

# 2. Menstrual cycle timeline (~28 days)
def menstrual():
    d = Drawing(360, 180)
    ox, oy, w = 40, 60, 280
    d.add(Line(ox, oy, ox+w, oy, strokeColor=GREY, strokeWidth=1.2))
    # day ticks
    for day in (0, 4, 14, 28):
        x = ox + w*day/28.0
        d.add(Line(x, oy-4, x, oy+4, strokeColor=GREY, strokeWidth=1))
        lab(d, x, oy-14, 'Day %d'%day, black, 7, 'middle')
    # phase bands (uterus)
    def band(d0, d1, col, name, yy):
        x0 = ox + w*d0/28.0; x1 = ox + w*d1/28.0
        d.add(Rect(x0, yy, x1-x0, 16, fillColor=col, strokeColor=white, strokeWidth=0.6))
        lab(d, (x0+x1)/2, yy+5, name, white, 6.6, 'middle')
    band(0,4, RED, 'Menstrual', oy+10)
    band(4,14, HexColor('#7a3b8f'), 'Proliferation', oy+10)
    band(14,28, BLUE, 'Secretory', oy+10)
    lab(d, ox-4, oy+15, 'Uterus', black, 7, 'end')
    # ovulation marker at day 14
    xv = ox + w*14/28.0
    d.add(Line(xv, oy+28, xv, oy+48, strokeColor=GREEN, strokeWidth=1, strokeDashArray=[2,2]))
    lab(d, xv, oy+52, 'Ovulation (LH)', GREEN, 7, 'middle')
    lab(d, ox, oy+72, 'Follicular phase (FSH, oestrogen) | Luteal phase (progesterone)', black, 6.8)
    lab(d, 180, 12, 'Menstrual cycle \u2248 28 days', black, 8.4, 'middle')
    return d

# 3. Self vs cross pollination
def pollination():
    d = Drawing(340, 160)
    def flwr(cx):
        d.add(Line(cx, 20, cx, 60, strokeColor=GREEN, strokeWidth=2))
        for s in (-1,1):
            d.add(Polygon([cx,60,cx+s*22,95,cx+s*12,110], fillColor=HexColor('#eab6d0'), strokeColor=PINK))
        d.add(Ellipse(cx, 95, 5, 8, fillColor=HexColor('#7a9f3d'), strokeColor=None))  # stigma
        d.add(Ellipse(cx-14, 88, 4, 6, fillColor=YEL, strokeColor=None))  # anther
    flwr(80)
    d.add(Line(66, 88, 76, 96, strokeColor=RED, strokeWidth=1.2))
    lab(d, 80, 130, 'Self-pollination', RED, 8, 'middle'); lab(d,80,120,'(same flower)',black,6.6,'middle')
    flwr(210); flwr(290)
    d.add(Line(196, 88, 286, 96, strokeColor=BLUE, strokeWidth=1.2))
    d.add(Polygon([286,96,280,92,281,99], fillColor=BLUE, strokeColor=None))
    lab(d, 250, 130, 'Cross-pollination', BLUE, 8, 'middle'); lab(d,250,120,'(another flower, same species)',black,6.2,'middle')
    lab(d, 170, 10, 'Pollen travels anther \u2192 stigma', black, 7.6, 'middle')
    return d

save(flower(), 'rp_flower')
save(menstrual(), 'rp_menstrual')
save(pollination(), 'rp_pollination')
