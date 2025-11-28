# -*- coding: utf-8 -*-
"""Original diagrams for Chapter 5 (Friction)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs5/"
os.makedirs(OUT, exist_ok=True)
BOX = HexColor('#cfe0f2'); EDGE = HexColor('#2f4b8f'); RED = HexColor('#c0352b'); BLUE = HexColor('#1f6fd6'); GREEN = HexColor('#1f7a3d'); AX = HexColor('#333333')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow(d, x1, y1, x2, y2, col, w=2.4, head=8):
    d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=w)); a = math.atan2(y2-y1, x2-x1)
    for s in (0.42, -0.42):
        d.add(Line(x2, y2, x2-head*math.cos(a-s), y2-head*math.sin(a-s), strokeColor=col, strokeWidth=w))

# 1. Forces on a block on a surface
def forces_block():
    d = Drawing(340, 180)
    d.add(Line(20, 60, 320, 60, strokeColor=HexColor('#8a6d3b'), strokeWidth=2))   # ground
    for x in range(26, 320, 16):
        d.add(Line(x, 60, x-6, 52, strokeColor=HexColor('#8a6d3b'), strokeWidth=1))
    d.add(Rect(130, 61, 80, 46, fillColor=BOX, strokeColor=EDGE, strokeWidth=1))
    arrow(d, 210, 84, 290, 84, BLUE)                 # applied force / motion
    d.add(String(250, 92, 'applied force (motion)', fontSize=8, textAnchor='middle', fillColor=BLUE))
    arrow(d, 130, 84, 55, 84, RED)                   # friction
    d.add(String(80, 92, 'friction', fontSize=8.5, textAnchor='middle', fillColor=RED))
    arrow(d, 170, 61, 170, 20, GREEN)                # weight
    d.add(String(170, 10, 'weight (W)', fontSize=8, textAnchor='middle', fillColor=GREEN))
    arrow(d, 170, 107, 170, 150, AX)                 # normal reaction
    d.add(String(170, 156, 'normal reaction (R)', fontSize=8, textAnchor='middle', fillColor=black))
    d.add(String(170, 128, 'friction opposes the motion', fontSize=8, textAnchor='middle', fillColor=HexColor('#555555')))
    return d

# 2. Static / limiting / dynamic graph
def friction_graph():
    d = Drawing(320, 210); ox, oy, w, h = 40, 40, 250, 140
    d.add(Line(ox, oy, ox+w, oy, strokeColor=AX, strokeWidth=1.3))
    d.add(Line(ox, oy, ox, oy+h, strokeColor=AX, strokeWidth=1.3))
    d.add(Polygon([ox+w, oy, ox+w-5, oy+3, ox+w-5, oy-3], fillColor=AX))
    d.add(Polygon([ox, oy+h, ox-3, oy+h-5, ox+3, oy+h-5], fillColor=AX))
    d.add(String(ox+w, oy-12, 'applied force', fontSize=8, textAnchor='end', fillColor=black))
    d.add(String(ox-6, oy+h-4, 'friction', fontSize=8, textAnchor='end', fillColor=black))
    # static region: y = x (45 deg) up to limiting
    px, py = ox+120, oy+110
    d.add(Line(ox, oy, px, py, strokeColor=BLUE, strokeWidth=2))   # static (rising)
    d.add(Line(px, py-10, ox+w-10, py-10, strokeColor=RED, strokeWidth=2))  # dynamic (slightly lower, flat)
    # dashed drop
    d.add(Line(px, py, px, py-10, strokeColor=HexColor('#999999'), strokeWidth=0.8, strokeDashArray=[2,2]))
    d.add(String(ox+55, oy+75, 'static', fontSize=8, fillColor=BLUE))
    d.add(String(px+6, py+4, 'limiting (max)', fontSize=7.5, fillColor=black))
    d.add(String(ox+185, py-20, 'dynamic', fontSize=8, fillColor=RED))
    d.add(String(ox+w/2, 14, 'Friction grows (static) \u2192 peaks (limiting) \u2192 drops once moving (dynamic)',
                 fontSize=7.8, textAnchor='middle', fillColor=black))
    return d

save(forces_block(), 'fr_forces')
save(friction_graph(), 'fr_graph')
