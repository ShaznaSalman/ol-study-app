# -*- coding: utf-8 -*-
"""Original diagrams for G11 ICT Lesson 5 (Web design)."""
import os
from reportlab.graphics.shapes import Drawing, Line, String, Rect
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11ict5') + '/'
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica'; FC = 'Courier-Bold'; ST = HexColor('#1f4e79')

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def structure():
    d = Drawing(345, 190)
    d.add(Rect(20, 10, 220, 170, fillColor=HexColor('#eef4fb'), strokeColor=ST, strokeWidth=1.2))
    d.add(Rect(40, 112, 180, 46, fillColor=HexColor('#fff6d6'), strokeColor=HexColor('#b26a00'), strokeWidth=1))
    d.add(Rect(40, 26, 180, 74, fillColor=HexColor('#e3f3e3'), strokeColor=HexColor('#2e7d32'), strokeWidth=1))
    lines = [(28, 166, '<html>', ST), (48, 146, '<head>', HexColor('#b26a00')), (60, 130, '<title> ... </title>', black),
             (48, 116, '</head>', HexColor('#b26a00')), (48, 88, '<body>', HexColor('#2e7d32')), (60, 72, '<h1> heading </h1>', black),
             (60, 56, '<p> paragraph </p>', black), (48, 32, '</body>', HexColor('#2e7d32')), (28, 14, '</html>', ST)]
    for x, y, t, c in lines:
        d.add(String(x, y, t, fontName=FC, fontSize=9.5, fillColor=c))
    for y, t in ((140, 'head: page information,'), (128, 'title shown on title bar'), (70, 'body: content shown'), (58, 'in the browser window')):
        d.add(String(250, y, t, fontName=F, fontSize=9, fillColor=black))
    return d

def sitemap():
    d = Drawing(345, 130)
    def box(cx, y, t):
        w = 74
        d.add(Rect(cx - w / 2, y, w, 22, fillColor=HexColor('#e3eef9'), strokeColor=ST, strokeWidth=1))
        d.add(String(cx, y + 7.5, t, fontName=F, fontSize=9, textAnchor='middle'))
    box(172, 100, 'Home page')
    kids = [(45, 'About us'), (130, 'Academics'), (215, 'Sports'), (300, 'Contact')]
    for cx, t in kids:
        d.add(Line(172, 100, cx, 76, strokeColor=ST, strokeWidth=1)); box(cx, 54, t)
    for cx, t in ((100, 'Science'), (160, 'Arts')):
        d.add(Line(130, 54, cx, 34, strokeColor=ST, strokeWidth=1)); box(cx, 12, t)
    return d

save(structure(), 'ict5_structure'); save(sitemap(), 'ict5_sitemap')
