# -*- coding: utf-8 -*-
"""Original diagrams for G11 Science Ch12 (Electrochemistry)."""
import os
from reportlab.graphics.shapes import Drawing, Line, String, Rect, Circle
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c12') + '/'
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica'; GREY = HexColor('#555555')

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def beaker(d, x, y, w, h, col):
    d.add(Rect(x + 1, y + 1, w - 2, h * 0.6, fillColor=HexColor(col), strokeColor=None))
    d.add(Line(x, y, x, y + h, strokeColor=GREY, strokeWidth=1.3)); d.add(Line(x + w, y, x + w, y + h, strokeColor=GREY, strokeWidth=1.3)); d.add(Line(x, y, x + w, y, strokeColor=GREY, strokeWidth=1.3))

def cell():
    d = Drawing(170, 190)
    beaker(d, 25, 20, 120, 100, '#e3eef8')
    d.add(Rect(48, 40, 12, 105, fillColor=HexColor('#9e9e9e'), strokeColor=GREY)); d.add(Rect(110, 40, 12, 105, fillColor=HexColor('#c97b3a'), strokeColor=GREY))
    d.add(Line(54, 145, 54, 170, strokeColor=black, strokeWidth=1.2)); d.add(Line(116, 145, 116, 170, strokeColor=black, strokeWidth=1.2))
    d.add(Line(54, 170, 72, 170, strokeColor=black, strokeWidth=1.2)); d.add(Line(98, 170, 116, 170, strokeColor=black, strokeWidth=1.2))
    d.add(Circle(85, 170, 13, fillColor=HexColor('#ffffff'), strokeColor=black, strokeWidth=1.2)); d.add(String(85, 166, 'A', fontName='Helvetica-Bold', fontSize=10, textAnchor='middle', fillColor=black))
    for y in (60, 75, 90):
        d.add(Circle(126, y, 2.5, fillColor=None, strokeColor=GREY, strokeWidth=0.8))
    d.add(String(54, 28, 'Zn', fontName='Helvetica-Bold', fontSize=10, textAnchor='middle', fillColor=black)); d.add(String(116, 28, 'Cu', fontName='Helvetica-Bold', fontSize=10, textAnchor='middle', fillColor=black))
    d.add(String(30, 150, 'anode (−)', fontName=F, fontSize=8.5, textAnchor='middle', fillColor=HexColor('#c0352b')))
    d.add(String(140, 150, 'cathode (+)', fontName=F, fontSize=8.5, textAnchor='middle', fillColor=HexColor('#2f6fb0')))
    d.add(String(85, 182, 'electrons →', fontName=F, fontSize=8.5, textAnchor='middle', fillColor=black))
    d.add(String(85, 6, 'dilute H2SO4; H2 bubbles on Cu', fontName=F, fontSize=8.5, textAnchor='middle', fillColor=black))
    return d

def electrolysis():
    d = Drawing(170, 190)
    beaker(d, 25, 20, 120, 100, '#cfe3f3')
    d.add(Rect(52, 40, 10, 105, fillColor=HexColor('#333333'), strokeColor=None)); d.add(Rect(108, 40, 10, 105, fillColor=HexColor('#333333'), strokeColor=None))
    d.add(Line(57, 145, 57, 170, strokeColor=black, strokeWidth=1.2)); d.add(Line(113, 145, 113, 170, strokeColor=black, strokeWidth=1.2))
    d.add(Line(57, 170, 78, 170, strokeColor=black, strokeWidth=1.2)); d.add(Line(92, 170, 113, 170, strokeColor=black, strokeWidth=1.2))
    d.add(Line(78, 160, 78, 180, strokeColor=black, strokeWidth=1.5)); d.add(Line(92, 164, 92, 176, strokeColor=black, strokeWidth=3))
    d.add(String(70, 180, '+', fontName='Helvetica-Bold', fontSize=10, fillColor=black)); d.add(String(96, 180, '−', fontName='Helvetica-Bold', fontSize=10, fillColor=black))
    d.add(String(30, 150, 'anode (+)', fontName=F, fontSize=8.5, textAnchor='middle', fillColor=HexColor('#c0352b')))
    d.add(String(140, 150, 'cathode (−)', fontName=F, fontSize=8.5, textAnchor='middle', fillColor=HexColor('#2f6fb0')))
    d.add(String(57, 28, 'anions', fontName=F, fontSize=8.5, textAnchor='middle', fillColor=black)); d.add(String(113, 28, 'cations', fontName=F, fontSize=8.5, textAnchor='middle', fillColor=black))
    d.add(String(85, 6, 'carbon electrodes in electrolyte', fontName=F, fontSize=8.5, textAnchor='middle', fillColor=black))
    return d

def both():
    d = Drawing(355, 195)
    for i, g in enumerate((cell(), electrolysis())):
        g.translate(i * 182, 0)
        d.add(g)
    return d

save(both(), 'g11c12_cells')
