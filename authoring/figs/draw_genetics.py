# -*- coding: utf-8 -*-
"""Original diagrams for Chapter 20 (Inheritance)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs20/"
os.makedirs(OUT, exist_ok=True)
RED=HexColor('#c0352b'); BLUE=HexColor('#2f6fb0'); GREEN=HexColor('#1f7a3d'); GREY=HexColor('#555555'); PUR=HexColor('#7a3b8f'); PINK=HexColor('#d46a9f')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

# 1. Punnett square for Tt x Tt
def punnett():
    d = Drawing(260, 240)
    x0, y0, s = 70, 60, 70
    # gamete labels
    d.add(String(x0+s/2, y0+2*s+20, 'T', fontSize=13, textAnchor='middle', fillColor=BLUE))
    d.add(String(x0+3*s/2, y0+2*s+20, 't', fontSize=13, textAnchor='middle', fillColor=BLUE))
    d.add(String(x0-18, y0+3*s/2-6, 'T', fontSize=13, textAnchor='middle', fillColor=RED))
    d.add(String(x0-18, y0+s/2-6, 't', fontSize=13, textAnchor='middle', fillColor=RED))
    cells = [['TT','Tt'],['Tt','tt']]
    cols = [[GREEN,HexColor('#6aa84f')],[HexColor('#6aa84f'),HexColor('#b5651d')]]
    for r in range(2):
        for c in range(2):
            xx=x0+c*s; yy=y0+(1-r)*s
            d.add(Rect(xx, yy, s, s, fillColor=HexColor('#eef3f7'), strokeColor=GREY, strokeWidth=1.2))
            d.add(String(xx+s/2, yy+s/2-6, cells[r][c], fontSize=14, textAnchor='middle', fillColor=cols[r][c]))
    d.add(String(130, y0+2*s+34, 'Tt \u00d7 Tt  (F1 self-cross)', fontSize=9, textAnchor='middle', fillColor=black))
    d.add(String(130, 36, 'Genotype 1 TT : 2 Tt : 1 tt', fontSize=8.6, textAnchor='middle', fillColor=black))
    d.add(String(130, 22, 'Phenotype 3 tall : 1 short', fontSize=8.6, textAnchor='middle', fillColor=GREEN))
    return d

# 2. Sex determination
def sex_det():
    d = Drawing(300, 220)
    d.add(String(75, 200, 'Mother', fontSize=9, textAnchor='middle', fillColor=PINK))
    d.add(String(75, 186, 'XX', fontSize=12, textAnchor='middle', fillColor=PINK))
    d.add(String(225, 200, 'Father', fontSize=9, textAnchor='middle', fillColor=BLUE))
    d.add(String(225, 186, 'XY', fontSize=12, textAnchor='middle', fillColor=BLUE))
    # gametes
    for x,lab,col in [(55,'X',PINK),(95,'X',PINK)]:
        d.add(Line(75,180,x,158,strokeColor=GREY,strokeWidth=0.8)); d.add(Circle(x,150,10,fillColor=PINK,strokeColor=None)); d.add(String(x,146,lab,fontSize=9,textAnchor='middle',fillColor=white))
    for x,lab,col in [(205,'X',BLUE),(245,'Y',HexColor('#777777'))]:
        d.add(Line(225,180,x,158,strokeColor=GREY,strokeWidth=0.8)); d.add(Circle(x,150,10,fillColor=col,strokeColor=None)); d.add(String(x,146,lab,fontSize=9,textAnchor='middle',fillColor=white))
    d.add(String(75,166,'eggs',fontSize=7,textAnchor='middle',fillColor=black)); d.add(String(225,166,'sperms',fontSize=7,textAnchor='middle',fillColor=black))
    # offspring
    offs = [(70,'XX','Girl',PINK),(150,'XY','Boy',BLUE),(230,'XX','Girl',PINK)]
    for x,g,ph,col in [(60,'XX','Girl',PINK),(130,'XY','Boy',BLUE),(200,'XX','Girl',PINK),(270,'XY','Boy',BLUE)]:
        d.add(Rect(x-22,70,44,34,rx=4,ry=4,fillColor=HexColor('#eef3f7'),strokeColor=col,strokeWidth=1.2))
        d.add(String(x,90,g,fontSize=10,textAnchor='middle',fillColor=col))
        d.add(String(x,78,ph,fontSize=8,textAnchor='middle',fillColor=black))
    d.add(String(150,44,'Each child: 50% girl, 50% boy', fontSize=8.6, textAnchor='middle', fillColor=GREEN))
    d.add(String(150,30,'The father\u2019s X or Y decides the sex', fontSize=7.8, textAnchor='middle', fillColor=black))
    return d

# 3. DNA double helix
def dna():
    d = Drawing(220, 240)
    cx=110
    pairs=[('A','T',RED,BLUE),('T','A',BLUE,RED),('C','G',GREEN,PUR),('G','C',PUR,GREEN),('A','T',RED,BLUE),('T','A',BLUE,RED),('C','G',GREEN,PUR)]
    n=len(pairs)
    for i,(b1,b2,c1,c2) in enumerate(pairs):
        y=30+i*28
        off=28*math.sin(i*0.7)
        x1=cx-34+off*0.5; x2=cx+34+off*0.5
        d.add(Line(x1,y,x2,y,strokeColor=HexColor('#cccccc'),strokeWidth=1))
        d.add(Circle(x1,y,7,fillColor=c1,strokeColor=None)); d.add(String(x1,y-3,b1,fontSize=7,textAnchor='middle',fillColor=white))
        d.add(Circle(x2,y,7,fillColor=c2,strokeColor=None)); d.add(String(x2,y-3,b2,fontSize=7,textAnchor='middle',fillColor=white))
    # backbone curves (approximate)
    import math as m
    ptsL=[]; ptsR=[]
    for i in range(n):
        y=30+i*28; off=28*m.sin(i*0.7)
        ptsL+=[cx-34+off*0.5, y]; ptsR+=[cx+34+off*0.5, y]
    d.add(Polygon(ptsL+list(reversed(ptsR)), fillColor=None, strokeColor=None))
    for i in range(n-1):
        y=30+i*28; off=28*m.sin(i*0.7); off2=28*m.sin((i+1)*0.7); y2=30+(i+1)*28
        d.add(Line(cx-34+off*0.5,y,cx-34+off2*0.5,y2,strokeColor=HexColor('#8a5a2b'),strokeWidth=2))
        d.add(Line(cx+34+off*0.5,y,cx+34+off2*0.5,y2,strokeColor=HexColor('#8a5a2b'),strokeWidth=2))
    d.add(String(cx,16,'DNA double helix (A\u2013T, C\u2013G)', fontSize=8.4, textAnchor='middle', fillColor=black))
    return d

save(punnett(), 'ge_punnett')
save(sex_det(), 'ge_sex')
save(dna(), 'ge_dna')
