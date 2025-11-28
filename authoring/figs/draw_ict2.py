# -*- coding: utf-8 -*-
"""Original diagrams for G10 ICT Chapter 2."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs_ict2/"
os.makedirs(OUT, exist_ok=True)
BLUE=HexColor('#2f6fb0'); GREEN=HexColor('#1f7a3d'); GREY=HexColor('#555555'); ORANGE=HexColor('#b5651d'); PUR=HexColor('#7a3b8f'); RED=HexColor('#c0352b')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow(d, x1, y1, x2, y2, col, w=1.8, head=7):
    d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=w)); a=math.atan2(y2-y1,x2-x1)
    for s in (0.4,-0.4):
        d.add(Line(x2,y2,x2-head*math.cos(a-s),y2-head*math.sin(a-s),strokeColor=col,strokeWidth=w))

def box(d,x,y,w,h,t,col,fs=8.5,tc=white):
    d.add(Rect(x,y,w,h,rx=4,ry=4,fillColor=col,strokeColor=None))
    d.add(String(x+w/2,y+h/2-fs*0.35,t,fontSize=fs,textAnchor='middle',fillColor=tc))

# 1. Computer system block diagram
def system():
    d = Drawing(360, 210)
    box(d, 16, 100, 70, 34, 'INPUT', BLUE)
    box(d, 274, 100, 70, 34, 'OUTPUT', ORANGE)
    # CPU box group
    d.add(Rect(120, 70, 120, 96, rx=5, ry=5, fillColor=HexColor('#eef3f7'), strokeColor=GREY, strokeWidth=1.2))
    d.add(String(180, 150, 'CPU', fontSize=9, textAnchor='middle', fillColor=black))
    box(d, 128, 120, 104, 22, 'Control Unit (CU)', GREEN, fs=7.6)
    box(d, 128, 94, 50, 20, 'ALU', RED, fs=7.6)
    box(d, 182, 94, 50, 20, 'Registers', PUR, fs=7)
    # memory
    box(d, 120, 30, 120, 26, 'Memory (RAM / ROM)', HexColor('#0e6b6b'), fs=7.6)
    arrow(d, 86, 117, 120, 117, GREY); arrow(d, 240, 117, 274, 117, GREY)
    arrow(d, 180, 70, 180, 56, GREY); arrow(d, 168, 56, 168, 70, GREY)
    d.add(String(180, 14, 'Input \u2192 CPU (+ memory) \u2192 Output', fontSize=8.6, textAnchor='middle', fillColor=black))
    return d

# 2. Network topologies
def topologies():
    d = Drawing(360, 210)
    def node(x,y): d.add(Circle(x,y,5,fillColor=BLUE,strokeColor=None))
    # Star (top-left)
    cx,cy=70,165; d.add(Rect(cx-5,cy-5,10,10,fillColor=GREY,strokeColor=None))
    for a in range(0,360,60):
        x=cx+30*math.cos(math.radians(a)); y=cy+30*math.sin(math.radians(a))
        d.add(Line(cx,cy,x,y,strokeColor=GREY,strokeWidth=0.8)); node(x,y)
    d.add(String(70,120,'Star',fontSize=8,textAnchor='middle',fillColor=black))
    # Bus (top-right)
    bx=200; d.add(Line(bx,165,bx+110,165,strokeColor=GREY,strokeWidth=1.4))
    for x in (bx+15,bx+45,bx+75,bx+95):
        d.add(Line(x,165,x,180,strokeColor=GREY,strokeWidth=0.8)); node(x,182)
    d.add(String(bx+55,120,'Bus',fontSize=8,textAnchor='middle',fillColor=black))
    # Ring (bottom-left)
    cx,cy=70,60; pts=[]
    for a in range(0,360,60):
        x=cx+28*math.cos(math.radians(a)); y=cy+28*math.sin(math.radians(a)); pts.append((x,y)); node(x,y)
    for i in range(len(pts)):
        d.add(Line(pts[i][0],pts[i][1],pts[(i+1)%len(pts)][0],pts[(i+1)%len(pts)][1],strokeColor=GREY,strokeWidth=0.9))
    d.add(String(70,18,'Ring',fontSize=8,textAnchor='middle',fillColor=black))
    # Mesh (bottom-right)
    cx,cy=255,60; pts=[]
    for a in range(0,360,72):
        x=cx+28*math.cos(math.radians(a)); y=cy+28*math.sin(math.radians(a)); pts.append((x,y))
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            d.add(Line(pts[i][0],pts[i][1],pts[j][0],pts[j][1],strokeColor=HexColor('#aab2bb'),strokeWidth=0.7))
    for x,y in pts: node(x,y)
    d.add(String(255,18,'Mesh',fontSize=8,textAnchor='middle',fillColor=black))
    d.add(String(180,196,'Network topologies', fontSize=9, textAnchor='middle', fillColor=black))
    return d

save(system(), 'ic2_system')
save(topologies(), 'ic2_topologies')
