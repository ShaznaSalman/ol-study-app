# -*- coding: utf-8 -*-
"""Original diagrams for Chapter 7 (the mole)."""
import os
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Circle, Polygon
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf
OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs7/"
os.makedirs(OUT, exist_ok=True)
BOX = HexColor('#e8eef3'); EDGE = HexColor('#2f4b8f'); GREEN = HexColor('#1f7a3d'); GREY=HexColor('#555555')

def save(d, name):
    tmp=OUT+name+'.pdf'; renderPDF.drawToFile(d,tmp)
    doc=pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote',name)

def mole_concept():
    d = Drawing(360, 170)
    items=[('1 mol C','12 g'),('1 mol Na','23 g'),('1 mol H2O','18 g'),('1 mol CO2','44 g')]
    x=15
    for name,mass in items:
        d.add(Rect(x,70,72,46,rx=5,ry=5,fillColor=BOX,strokeColor=EDGE,strokeWidth=1.1))
        d.add(String(x+36,98,name,fontSize=9,textAnchor='middle',fillColor=black,fontName='Helvetica-Bold'))
        d.add(String(x+36,80,mass,fontSize=9,textAnchor='middle',fillColor=GREEN,fontName='Helvetica-Bold'))
        x+=85
    d.add(String(180,45,'Each = 1 mole = the SAME number of particles',fontSize=9,textAnchor='middle',fillColor=black))
    d.add(String(180,27,'6.022 \u00d7 10\u00b2\u00b3  (the Avogadro constant, L)',fontSize=9.5,textAnchor='middle',fillColor=EDGE,fontName='Helvetica-Bold'))
    return d

def mole_triangle():
    d = Drawing(200, 180)
    # triangle
    d.add(Polygon([100,160, 25,25, 175,25], fillColor=HexColor('#eef3f6'), strokeColor=EDGE, strokeWidth=1.4))
    d.add(Line(25,92,175,92,strokeColor=EDGE,strokeWidth=1.2))   # horizontal divider
    d.add(Line(100,92,100,25,strokeColor=EDGE,strokeWidth=1.2))  # vertical divider (bottom)
    d.add(String(100,118,'m',fontSize=22,textAnchor='middle',fillColor=black,fontName='Helvetica-Bold'))
    d.add(String(62,52,'n',fontSize=20,textAnchor='middle',fillColor=black,fontName='Helvetica-Bold'))
    d.add(String(138,52,'M',fontSize=20,textAnchor='middle',fillColor=black,fontName='Helvetica-Bold'))
    d.add(String(100,10,'m = mass,  n = moles,  M = molar mass',fontSize=7.8,textAnchor='middle',fillColor=black))
    d.add(String(100,172,'n = m / M     m = n \u00d7 M     M = m / n',fontSize=8.5,textAnchor='middle',fillColor=GREEN,fontName='Helvetica-Bold'))
    return d

save(mole_concept(),'mole_concept')
save(mole_triangle(),'mole_triangle')
