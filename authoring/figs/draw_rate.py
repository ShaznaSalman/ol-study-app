# -*- coding: utf-8 -*-
"""Original diagrams for Chapter 17 (Rate of Reactions)."""
import os
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs17/"
os.makedirs(OUT, exist_ok=True)
RED=HexColor('#c0352b'); BLUE=HexColor('#2f6fb0'); GREEN=HexColor('#1f7a3d'); GREY=HexColor('#555555'); ORANGE=HexColor('#b5651d'); PUR=HexColor('#7a3b8f')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

# 1. Four factors affecting rate
def factors():
    d = Drawing(330, 190)
    items = [('Surface area','powder > lump', GREEN, 160),
             ('Temperature','hotter = faster', RED, 118),
             ('Concentration','more conc. = faster', BLUE, 76),
             ('Catalyst','speeds up, not used up', PUR, 34)]
    for title, sub, col, y in items:
        d.add(Rect(14, y, 150, 30, rx=4, ry=4, fillColor=col, strokeColor=None))
        d.add(String(89, y+17, title, fontSize=9, textAnchor='middle', fillColor=white))
        d.add(String(89, y+5, sub, fontSize=6.6, textAnchor='middle', fillColor=white))
        d.add(String(178, y+13, '\u2191 more collisions / unit time', fontSize=7.4, fillColor=black))
    d.add(String(165, 14, 'Factors that increase the rate of a reaction', fontSize=8, textAnchor='middle', fillColor=black))
    return d

# 2. Surface area: lump vs powder collisions
def collisions():
    d = Drawing(330, 170)
    # lump
    d.add(Rect(35, 60, 60, 60, fillColor=HexColor('#d8c0a0'), strokeColor=GREY, strokeWidth=1))
    d.add(String(65, 48, 'lump (small surface)', fontSize=7.4, textAnchor='middle', fillColor=black))
    for (x,y) in [(30,70),(30,95),(30,110),(100,70),(100,95),(100,110),(65,125),(65,55)]:
        d.add(Circle(x,y,3.2, fillColor=BLUE, strokeColor=None))
    # powder (many small bits)
    import random
    random.seed(3)
    for i in range(16):
        x=200+ (i%4)*22; y=60+(i//4)*16
        d.add(Rect(x, y, 10, 10, fillColor=HexColor('#d8c0a0'), strokeColor=GREY, strokeWidth=0.5))
    d.add(String(243, 48, 'powder (large surface)', fontSize=7.4, textAnchor='middle', fillColor=black))
    for i in range(22):
        x=195+(i*11)%80; y=58+(i*7)%66
        d.add(Circle(x,y,2.6, fillColor=RED, strokeColor=None))
    d.add(String(65, 150, 'few acid particles can hit', fontSize=7, textAnchor='middle', fillColor=BLUE))
    d.add(String(243, 150, 'many acid particles can hit', fontSize=7, textAnchor='middle', fillColor=RED))
    d.add(String(165, 14, 'More surface area \u2192 more collisions \u2192 faster reaction', fontSize=8.2, textAnchor='middle', fillColor=GREEN))
    return d

save(factors(), 'rt_factors')
save(collisions(), 'rt_collisions')
