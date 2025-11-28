# -*- coding: utf-8 -*-
"""Original diagrams for Chapter 8 (characteristics of organisms)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Circle, Polygon, Ellipse
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf
OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs8/"
os.makedirs(OUT, exist_ok=True)
BOX=HexColor('#e8f1e8'); EDGE=HexColor('#1f7a3d'); BLUE=HexColor('#1f6fd6'); GREY=HexColor('#555555'); GREEN=HexColor('#1f7a3d')

def save(d,name):
    tmp=OUT+name+'.pdf'; renderPDF.drawToFile(d,tmp)
    doc=pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote',name)

def arrow(d,x1,y1,x2,y2,col=GREY,w=1.6,head=6):
    d.add(Line(x1,y1,x2,y2,strokeColor=col,strokeWidth=w)); a=math.atan2(y2-y1,x2-x1)
    for s in (0.4,-0.4): d.add(Line(x2,y2,x2-head*math.cos(a-s),y2-head*math.sin(a-s),strokeColor=col,strokeWidth=w))

def levels():
    d=Drawing(360,100)
    items=['Cell','Tissue','Organ','System','Organism']
    x=8
    for i,t in enumerate(items):
        w=56+i*3
        d.add(Rect(x,40,w,30,rx=4,ry=4,fillColor=BOX,strokeColor=EDGE,strokeWidth=1.1))
        d.add(String(x+w/2,51,t,fontSize=9,textAnchor='middle',fillColor=black,fontName='Helvetica-Bold'))
        if i<len(items)-1: arrow(d,x+w+1,55,x+w+10,55)
        x+=w+11
    d.add(String(180,20,'Levels of organisation (simple \u2192 complex)',fontSize=8.5,textAnchor='middle',fillColor=black))
    return d

def photosynthesis():
    d=Drawing(360,110)
    d.add(String(180,80,'carbon dioxide  +  water',fontSize=10,textAnchor='middle',fillColor=black))
    arrow(d,120,60,240,60,EDGE,2,8)
    d.add(String(180,68,'light energy',fontSize=7.5,textAnchor='middle',fillColor=BLUE))
    d.add(String(180,48,'chlorophyll',fontSize=7.5,textAnchor='middle',fillColor=GREEN))
    d.add(String(180,30,'glucose  +  oxygen',fontSize=10,textAnchor='middle',fillColor=black))
    d.add(String(180,10,'6CO2 + 6H2O  \u2192  C6H12O6 + 6O2',fontSize=10,textAnchor='middle',fillColor=EDGE,fontName='Helvetica-Bold'))
    return d

def virus():
    d=Drawing(250,170)
    # original generic virus: polyhedral head + tail + fibres (bacteriophage-style, schematic)
    d.add(Polygon([85,150, 60,120, 60,95, 85,80, 110,95, 110,120], fillColor=HexColor('#cfe0f2'), strokeColor=EDGE, strokeWidth=1.3))
    d.add(Circle(85,118,9,fillColor=HexColor('#c0352b'),strokeColor=None))  # nucleic acid
    d.add(Rect(78,55,14,26,fillColor=HexColor('#bcbcbc'),strokeColor=GREY,strokeWidth=0.8))  # tail/sheath
    for dx in (-1,0,1):
        d.add(Line(85,55,85+dx*18,30,strokeColor=GREY,strokeWidth=1))  # tail fibres
    # labels
    d.add(Line(94,118,150,135,strokeColor=GREY,strokeWidth=0.6)); d.add(String(152,132,'nucleic acid',fontSize=7.5,fillColor=black))
    d.add(Line(108,110,150,105,strokeColor=GREY,strokeWidth=0.6)); d.add(String(152,102,'protein capsid',fontSize=7.5,fillColor=black))
    d.add(Line(90,62,150,62,strokeColor=GREY,strokeWidth=0.6)); d.add(String(152,59,'tail',fontSize=7.5,fillColor=black))
    d.add(String(85,12,'A virus (schematic)',fontSize=9,textAnchor='middle',fillColor=black,fontName='Helvetica-Bold'))
    return d

save(levels(),'org_levels'); save(photosynthesis(),'photosynthesis'); save(virus(),'virus')
