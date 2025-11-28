# -*- coding: utf-8 -*-
"""Original diagrams for G11 Science Ch1 (Living Tissues)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle, Ellipse
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs_g11c1/"
os.makedirs(OUT, exist_ok=True)
GREEN=HexColor('#1f7a3d'); BLUE=HexColor('#2f6fb0'); GREY=HexColor('#555555'); ORANGE=HexColor('#b5651d'); PUR=HexColor('#7a3b8f'); BROWN=HexColor('#8a5a2b'); YEL=HexColor('#e2a93b')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def box(d,x,y,w,h,t,col,fs=7.6,tc=white):
    d.add(Rect(x,y,w,h,rx=3,ry=3,fillColor=col,strokeColor=None))
    d.add(String(x+w/2,y+h/2-fs*0.35,t,fontSize=fs,textAnchor='middle',fillColor=tc))

def plant_tree():
    d = Drawing(360, 230)
    box(d, 140, 204, 100, 22, 'Plant tissues', HexColor('#333333'), fs=8)
    d.add(Line(165,204,95,182,strokeColor=GREY,strokeWidth=0.8)); d.add(Line(205,204,275,182,strokeColor=GREY,strokeWidth=0.8))
    box(d, 40, 160, 110, 22, 'Meristematic', GREEN, fs=7.6)
    box(d, 220, 160, 110, 22, 'Permanent', BLUE, fs=7.6)
    # meristematic children
    for i,t in enumerate(['Apical','Intercalary','Lateral']):
        d.add(Line(95,160,60,138-i*0,strokeColor=GREY,strokeWidth=0.5))
        box(d, 20, 118-i*24, 86, 18, t, HexColor('#2e9e52'), fs=7)
    # permanent children
    box(d, 180, 128, 72, 18, 'Simple', HexColor('#2f6fb0'), fs=7)
    box(d, 262, 128, 72, 18, 'Complex', HexColor('#2f6fb0'), fs=7)
    d.add(Line(245,160,216,146,strokeColor=GREY,strokeWidth=0.5)); d.add(Line(285,160,298,146,strokeColor=GREY,strokeWidth=0.5))
    for i,t in enumerate(['Parenchyma','Collenchyma','Sclerenchyma']):
        box(d, 150, 104-i*22, 90, 17, t, PUR, fs=6.6)
    for i,t in enumerate(['Xylem','Phloem']):
        box(d, 262, 104-i*22, 72, 17, t, ORANGE, fs=6.6)
    d.add(String(180, 8, 'Classification of plant tissues', fontSize=8, textAnchor='middle', fillColor=black))
    return d

def neuron():
    d = Drawing(360, 150)
    # cell body
    cx, cy = 90, 80
    d.add(Ellipse(cx, cy, 26, 20, fillColor=HexColor('#cfe0f2'), strokeColor=BLUE, strokeWidth=1.2))
    d.add(Circle(cx, cy, 7, fillColor=BLUE, strokeColor=None))
    d.add(String(cx, cy-26, 'cell body', fontSize=7, textAnchor='middle', fillColor=black))
    d.add(String(cx+2, cy+24, 'nucleus', fontSize=6.4, textAnchor='middle', fillColor=BLUE))
    # dendrites
    for a in (150, 180, 210):
        x=cx+30*math.cos(math.radians(a)); y=cy+30*math.sin(math.radians(a))
        d.add(Line(cx-20, cy, x-18, y, strokeColor=GREY, strokeWidth=1.4))
    d.add(String(32, cy+20, 'dendrites', fontSize=7, textAnchor='middle', fillColor=black))
    # axon with myelin segments
    ax0=116; axy=80
    d.add(Line(ax0, axy, 320, axy, strokeColor=BROWN, strokeWidth=1.4))
    for i in range(4):
        x=130+i*44
        d.add(Ellipse(x+16, axy, 16, 7, fillColor=YEL, strokeColor=GREY, strokeWidth=0.6))
    d.add(String(200, axy+22, 'axon with myelin sheath', fontSize=7, textAnchor='middle', fillColor=black))
    d.add(String(152, axy-16, 'node of Ranvier', fontSize=6.4, textAnchor='middle', fillColor=GREY))
    d.add(Line(146, axy-10, 146, axy-3, strokeColor=GREY, strokeWidth=0.6))
    # axon terminals
    for a in (-25, 0, 25):
        d.add(Line(320, axy, 338, axy+a*0.6, strokeColor=GREY, strokeWidth=1))
    d.add(String(180, 10, 'A neuron: impulses travel cell body \u2192 axon', fontSize=8, textAnchor='middle', fillColor=black))
    return d

save(plant_tree(), 'g11c1_plants')
save(neuron(), 'g11c1_neuron')
