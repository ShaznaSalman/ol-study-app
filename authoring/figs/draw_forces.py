# -*- coding: utf-8 -*-
"""Original concept diagrams for Chapter 4 (Newton's laws)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs4/"
os.makedirs(OUT, exist_ok=True)
BOX = HexColor('#cfe0f2'); EDGE = HexColor('#2f4b8f'); RED = HexColor('#c0352b'); BLUE = HexColor('#1f6fd6'); GREEN = HexColor('#1f7a3d')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow(d, x1, y1, x2, y2, col, w=2.4, head=8):
    d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=w))
    ang = math.atan2(y2-y1, x2-x1)
    for s in (0.42, -0.42):
        d.add(Line(x2, y2, x2-head*math.cos(ang-s), y2-head*math.sin(ang-s), strokeColor=col, strokeWidth=w))

def block(d, x, y, w, h, label=''):
    d.add(Rect(x, y, w, h, fillColor=BOX, strokeColor=EDGE, strokeWidth=1))
    if label:
        d.add(String(x+w/2, y+h/2-4, label, fontSize=11, textAnchor='middle', fillColor=black, fontName='Helvetica-Bold'))

# 1. Balanced vs unbalanced force
def balanced():
    d = Drawing(360, 170)
    # balanced
    block(d, 70, 110, 46, 32)
    arrow(d, 68, 126, 30, 126, BLUE); arrow(d, 118, 126, 156, 126, RED)
    d.add(String(43, 148, '10 N', fontSize=8, textAnchor='middle', fillColor=BLUE))
    d.add(String(142, 148, '10 N', fontSize=8, textAnchor='middle', fillColor=RED))
    d.add(String(93, 95, 'BALANCED \u2192 stays at rest', fontSize=8.5, textAnchor='middle', fillColor=black))
    # unbalanced
    block(d, 240, 110, 46, 32)
    arrow(d, 238, 126, 205, 126, BLUE); arrow(d, 288, 126, 345, 126, RED)
    d.add(String(221, 148, '10 N', fontSize=8, textAnchor='middle', fillColor=BLUE))
    d.add(String(320, 148, '15 N', fontSize=8, textAnchor='middle', fillColor=RED))
    d.add(String(270, 95, 'UNBALANCED \u2192 accelerates', fontSize=8.5, textAnchor='middle', fillColor=black))
    d.add(String(180, 25, 'Net force = 0 \u2192 no motion   |   Net force \u2260 0 \u2192 motion', fontSize=9, textAnchor='middle', fillColor=black))
    return d

# 2. F = ma
def fma():
    d = Drawing(300, 160)
    d.add(Line(20, 55, 280, 55, strokeColor=HexColor('#999999'), strokeWidth=1))  # ground
    block(d, 60, 56, 70, 44, 'm')
    arrow(d, 60, 78, 15, 78, BLUE)                 # applied force (push)
    d.add(String(35, 90, 'F', fontSize=13, textAnchor='middle', fillColor=BLUE, fontName='Helvetica-Bold'))
    arrow(d, 130, 120, 200, 120, RED)             # acceleration
    d.add(String(165, 130, 'a', fontSize=13, textAnchor='middle', fillColor=RED, fontName='Helvetica-Bold'))
    d.add(String(150, 25, 'F = m a   \u2192   bigger force = bigger a ;  bigger mass = smaller a',
                 fontSize=8.5, textAnchor='middle', fillColor=black))
    return d

# 3. Action-reaction
def action_reaction():
    d = Drawing(340, 150)
    block(d, 120, 70, 44, 40, 'A'); block(d, 176, 70, 44, 40, 'B')
    arrow(d, 118, 90, 60, 90, BLUE)               # B pushes A left (reaction on A)
    arrow(d, 222, 90, 280, 90, RED)               # A pushes B right (action on B)
    d.add(String(90, 100, 'reaction', fontSize=8, textAnchor='middle', fillColor=BLUE))
    d.add(String(252, 100, 'action', fontSize=8, textAnchor='middle', fillColor=RED))
    d.add(String(170, 45, 'For every action there is an equal and opposite reaction', fontSize=8.5, textAnchor='middle', fillColor=black))
    d.add(String(170, 28, '(the two forces act on different objects)', fontSize=8, textAnchor='middle', fillColor=HexColor('#555555')))
    return d

# 4. Weight = mg
def weight():
    d = Drawing(240, 180)
    block(d, 95, 110, 50, 38, 'm')
    arrow(d, 120, 108, 120, 55, GREEN, 2.6, 9)
    d.add(String(150, 82, 'W = m g', fontSize=12, textAnchor='start', fillColor=GREEN, fontName='Helvetica-Bold'))
    d.add(Line(40, 40, 200, 40, strokeColor=HexColor('#8a6d3b'), strokeWidth=2))
    for x in range(48, 200, 18):
        d.add(Line(x, 40, x-6, 32, strokeColor=HexColor('#8a6d3b'), strokeWidth=1))
    d.add(String(120, 18, 'Weight = force of gravity = mass \u00d7 g   (acts at the centre of gravity)',
                 fontSize=8, textAnchor='middle', fillColor=black))
    return d

save(balanced(), 'f_balanced')
save(fma(), 'f_fma')
save(action_reaction(), 'f_action')
save(weight(), 'f_weight')
