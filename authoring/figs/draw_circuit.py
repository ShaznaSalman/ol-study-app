# -*- coding: utf-8 -*-
"""Original diagrams for Chapter 19 (Current Electricity)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs19/"
os.makedirs(OUT, exist_ok=True)
RED=HexColor('#c0352b'); BLUE=HexColor('#2f6fb0'); GREEN=HexColor('#1f7a3d'); GREY=HexColor('#555555'); AX=HexColor('#333333')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def wire(d, pts, col=black, w=1.4):
    for i in range(len(pts)-1):
        d.add(Line(pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1], strokeColor=col, strokeWidth=w))

def cell(d, x, y):
    d.add(Line(x, y-9, x, y+9, strokeColor=black, strokeWidth=2.6))   # long = +
    d.add(Line(x+6, y-5, x+6, y+5, strokeColor=black, strokeWidth=1.4)) # short = -
    d.add(String(x-2, y+12, '+', fontSize=8, fillColor=black)); d.add(String(x+6, y+12, '\u2212', fontSize=8, fillColor=black))

def lampsym(d, cx, cy, r=10):
    d.add(Circle(cx, cy, r, fillColor=None, strokeColor=black, strokeWidth=1.3))
    d.add(Line(cx-r*0.7, cy-r*0.7, cx+r*0.7, cy+r*0.7, strokeColor=black, strokeWidth=1))
    d.add(Line(cx-r*0.7, cy+r*0.7, cx+r*0.7, cy-r*0.7, strokeColor=black, strokeWidth=1))

def meter(d, cx, cy, letter, col, r=11):
    d.add(Circle(cx, cy, r, fillColor=None, strokeColor=col, strokeWidth=1.4))
    d.add(String(cx, cy-4, letter, fontSize=10, textAnchor='middle', fillColor=col))

def resbox(d, x, y, w=34, h=12, label=None):
    d.add(Rect(x, y, w, h, fillColor=white, strokeColor=black, strokeWidth=1.2))
    if label: d.add(String(x+w/2, y+h+3, label, fontSize=7.4, textAnchor='middle', fillColor=black))

# 1. Basic circuit: cell, switch, lamp, ammeter in series, voltmeter across lamp
def circuit():
    d = Drawing(300, 200)
    # rectangle loop
    L,R2,B,T = 40, 260, 40, 150
    wire(d, [(L,B),(R2,B)]); wire(d, [(L,T),(L,B)]); wire(d, [(R2,T),(R2,B)])
    wire(d, [(L,T),(110,T)]); wire(d, [(150,T),(195,T)]); wire(d, [(225,T),(R2,T)])
    cell(d, 70, B); d.add(String(70, 24, 'cell', fontSize=7.4, textAnchor='middle', fillColor=black))
    # switch (top left gap 110-150)
    d.add(Circle(112, T, 2, fillColor=black)); d.add(Line(112, T, 146, T+9, strokeColor=black, strokeWidth=1.4)); d.add(Circle(148, T, 2, fillColor=black))
    d.add(String(130, T+13, 'switch', fontSize=7, textAnchor='middle', fillColor=black))
    # ammeter (top gap 195-225)
    meter(d, 210, T, 'A', GREEN); d.add(String(210, T+16, 'ammeter', fontSize=7, textAnchor='middle', fillColor=GREEN))
    # lamp on right side
    lampsym(d, R2, 95); d.add(String(R2+14, 95, 'bulb', fontSize=7.4, fillColor=black))
    # voltmeter across lamp (parallel)
    wire(d, [(R2, 108),(R2+0,108)])
    meter(d, 210, 70, 'V', BLUE)
    wire(d, [(210,81),(210,T)], col=BLUE, w=0.9); wire(d, [(210,59),(210,40)], col=BLUE, w=0.9)
    d.add(String(188, 70, 'voltmeter', fontSize=7, textAnchor='end', fillColor=BLUE))
    d.add(String(150, 14, 'Ammeter in series \u2022 Voltmeter across (parallel)', fontSize=8, textAnchor='middle', fillColor=black))
    return d

# 2. Series vs parallel
def series_parallel():
    d = Drawing(320, 200)
    # Series (top)
    wire(d, [(30,165),(30,185),(290,185),(290,165)])
    wire(d, [(30,165),(30,160)]); cell(d, 30, 150)
    wire(d, [(30,141),(30,130),(70,130)])
    resbox(d, 70, 124, label='R1'); wire(d,[(104,130),(130,130)])
    resbox(d, 130, 124, label='R2'); wire(d,[(164,130),(190,130)])
    resbox(d, 190, 124, label='R3'); wire(d,[(224,130),(290,130),(290,165)])
    d.add(String(160, 108, 'Series:  R = R1 + R2 + R3', fontSize=8.4, textAnchor='middle', fillColor=GREEN))
    # Parallel (bottom)
    cell(d, 30, 55); wire(d,[(30,46),(30,30),(70,30)]); wire(d,[(30,64),(30,80),(70,80)])
    for i,ry in enumerate((78, 58, 38)):
        resbox(d, 120, ry-6, label=('R%d'%(i+1)))
        wire(d,[(70,80),(70,ry),(120,ry)], w=0.9); wire(d,[(154,ry),(210,ry),(210,80)], w=0.9)
    wire(d,[(70,30),(70,80)]); wire(d,[(210,80),(210,30),(30,30)])
    d.add(String(260, 58, '1/R =', fontSize=8, fillColor=GREEN)); d.add(String(250,46,'1/R1+1/R2+1/R3',fontSize=7,fillColor=GREEN))
    d.add(String(160, 12, 'Parallel: current divides', fontSize=8, textAnchor='middle', fillColor=black))
    return d

# 3. Ohm's law V-I graph
def ohm_graph():
    d = Drawing(260, 190); ox, oy, w, h = 40, 35, 190, 130
    d.add(Line(ox, oy, ox+w, oy, strokeColor=AX, strokeWidth=1.3))
    d.add(Line(ox, oy, ox, oy+h, strokeColor=AX, strokeWidth=1.3))
    d.add(Polygon([ox+w, oy, ox+w-5, oy+3, ox+w-5, oy-3], fillColor=AX))
    d.add(Polygon([ox, oy+h, ox-3, oy+h-5, ox+3, oy+h-5], fillColor=AX))
    d.add(String(ox+w, oy-12, 'Current I (A)', fontSize=8, textAnchor='end', fillColor=black))
    d.add(String(ox+4, oy+h-2, 'Voltage V (V)', fontSize=8, textAnchor='start', fillColor=black))
    d.add(Line(ox, oy, ox+165, oy+118, strokeColor=BLUE, strokeWidth=2.2))
    d.add(String(ox+95, oy+95, 'V \u221d I', fontSize=10, fillColor=BLUE))
    d.add(String(ox+w/2, 12, 'Ohm\u2019s law: V/I = R (constant)', fontSize=8.4, textAnchor='middle', fillColor=GREEN))
    return d

save(circuit(), 'ce_circuit')
save(series_parallel(), 'ce_series_parallel')
save(ohm_graph(), 'ce_ohmgraph')
