# -*- coding: utf-8 -*-
"""Original logic-gate symbol diagrams for G10 ICT Chapter 4."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle, Path
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs_ict4/"
os.makedirs(OUT, exist_ok=True)
GREY=HexColor('#555555'); TEAL=HexColor('#0e6b6b'); BODY=HexColor('#cfe0f2'); EDGE=HexColor('#2f4b8f')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def leads(d, x, y, inputs=2, bubble=False, outx=None):
    # input leads
    if inputs==2:
        d.add(Line(x-18, y+9, x, y+9, strokeColor=GREY, strokeWidth=1.2))
        d.add(Line(x-18, y-9, x, y-9, strokeColor=GREY, strokeWidth=1.2))
    else:
        d.add(Line(x-18, y, x, y, strokeColor=GREY, strokeWidth=1.2))
    ox = outx if outx else x+42
    d.add(Line(ox, y, ox+18, y, strokeColor=GREY, strokeWidth=1.2))

def and_shape(d, x, y, bubble=False):
    # flat back + semicircle front
    d.add(Line(x, y-16, x, y+16, strokeColor=EDGE, strokeWidth=1.4))
    d.add(Line(x, y+16, x+16, y+16, strokeColor=EDGE, strokeWidth=1.4))
    d.add(Line(x, y-16, x+16, y-16, strokeColor=EDGE, strokeWidth=1.4))
    # arc (approx with polygon)
    pts=[]
    for a in range(-90,91,10):
        pts += [x+16+16*math.cos(math.radians(a)), y+16*math.sin(math.radians(a))]
    d.add(Polygon([x,y-16, x+16,y-16]+pts+[x+16,y+16, x,y+16], fillColor=BODY, strokeColor=EDGE, strokeWidth=1.4))
    endx=x+32
    if bubble:
        d.add(Circle(endx+4, y, 4, fillColor=white, strokeColor=EDGE, strokeWidth=1.2)); endx+=8
    return endx

def or_shape(d, x, y, bubble=False):
    pts=[]
    # back curve
    for t in range(0,11):
        yy=y-16+32*t/10.0
        xx=x+6*math.sin(math.pi*t/10.0)
        pts.append((xx,yy))
    # front point
    top=(x+2,y+16); tip=(x+40,y); bot=(x+2,y-16)
    poly=[top[0],top[1]]
    for t in range(0,11):
        yy=y+16-32*t/10.0; xx=x+2+38*math.sin(math.pi*t/20.0+0.0)
        # approximate pointed front
    # simpler: draw a leaf shape
    d.add(Polygon([x,y+16, x+40,y, x,y-16, x+8,y], fillColor=BODY, strokeColor=EDGE, strokeWidth=1.4))
    endx=x+40
    if bubble:
        d.add(Circle(endx+4, y, 4, fillColor=white, strokeColor=EDGE, strokeWidth=1.2)); endx+=8
    return endx

def not_shape(d, x, y):
    d.add(Polygon([x,y+14, x+26,y, x,y-14], fillColor=BODY, strokeColor=EDGE, strokeWidth=1.4))
    d.add(Circle(x+30, y, 4, fillColor=white, strokeColor=EDGE, strokeWidth=1.2))
    return x+34

def gate_cell(d, cx, cy, name, kind, expr, tt):
    # title
    d.add(String(cx, cy+34, name, fontSize=9, textAnchor='middle', fillColor=TEAL))
    gx=cx-30; gy=cy
    if kind=='AND': endx=and_shape(d,gx,gy); leads(d,gx,gy,2,outx=endx)
    elif kind=='OR': endx=or_shape(d,gx,gy); leads(d,gx,gy,2,outx=endx)
    elif kind=='NOT': endx=not_shape(d,gx,gy); leads(d,gx,gy,1,outx=endx)
    elif kind=='NAND': endx=and_shape(d,gx,gy,bubble=True); leads(d,gx,gy,2,outx=endx)
    elif kind=='NOR': endx=or_shape(d,gx,gy,bubble=True); leads(d,gx,gy,2,outx=endx)
    d.add(String(cx, cy-26, expr, fontSize=7.6, textAnchor='middle', fillColor=black))
    # mini truth table text
    d.add(String(cx+44, cy+12, tt[0], fontSize=6.6, textAnchor='start', fillColor=GREY))
    for i,row in enumerate(tt[1:]):
        d.add(String(cx+44, cy+12-(i+1)*9, row, fontSize=6.6, textAnchor='start', fillColor=black))

def gates():
    d = Drawing(360, 320)
    gate_cell(d, 80, 270, 'AND', 'AND', 'Q = A.B', ['A B Q','0 0 0','0 1 0','1 0 0','1 1 1'])
    gate_cell(d, 260, 270, 'OR', 'OR', 'Q = A+B', ['A B Q','0 0 0','0 1 1','1 0 1','1 1 1'])
    gate_cell(d, 80, 165, 'NOT', 'NOT', "Q = A'", ['A Q','0 1','1 0'])
    gate_cell(d, 260, 165, 'NAND', 'NAND', "Q = (A.B)'", ['A B Q','0 0 1','0 1 1','1 0 1','1 1 0'])
    gate_cell(d, 170, 60, 'NOR', 'NOR', "Q = (A+B)'", ['A B Q','0 0 1','0 1 0','1 0 0','1 1 0'])
    d.add(String(180, 8, 'Logic gate symbols & truth tables', fontSize=8.6, textAnchor='middle', fillColor=black))
    return d

save(gates(), 'ic4_gates')
