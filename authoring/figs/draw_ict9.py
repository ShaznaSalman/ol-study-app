# -*- coding: utf-8 -*-
"""Original diagrams for G10 ICT Chapter 9 (database)."""
import os
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs_ict9/"
os.makedirs(OUT, exist_ok=True)
GREY=HexColor('#555555'); BLUE=HexColor('#2f6fb0'); GREEN=HexColor('#1f7a3d'); ORANGE=HexColor('#b5651d'); HDR=HexColor('#d9e6ef'); RED=HexColor('#c0352b')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def hierarchy():
    d = Drawing(330, 200)
    rows = [('Field','one column / attribute', HexColor('#7a3b8f')),
            ('Record','a row = all fields of one item', BLUE),
            ('Table','a collection of records', GREEN),
            ('Relational DB','a collection of related tables', ORANGE)]
    for i,(t,desc,col) in enumerate(rows):
        y=160-i*38; w=90+i*18; x=20
        d.add(Rect(x, y, w, 26, rx=3, ry=3, fillColor=col, strokeColor=None))
        d.add(String(x+w/2, y+8, t, fontSize=8.5, textAnchor='middle', fillColor=white))
        d.add(String(x+w+10, y+8, desc, fontSize=7.8, textAnchor='start', fillColor=black))
        if i<3:
            d.add(Polygon([x+12, y, x+20, y, x+16, y-10], fillColor=GREY, strokeColor=None))
    d.add(String(165, 6, 'Fields \u2192 Record \u2192 Table \u2192 Relational database', fontSize=8, textAnchor='middle', fillColor=black))
    return d

def keys():
    d = Drawing(340, 200)
    # Student table
    d.add(String(70, 182, 'Student table', fontSize=8, textAnchor='middle', fillColor=GREEN))
    heads = ['AdmNo','Name']
    for i,h in enumerate(heads):
        d.add(Rect(20+i*50, 160, 50, 16, fillColor=HDR, strokeColor=GREY, strokeWidth=0.6))
        d.add(String(45+i*50, 165, h, fontSize=7, textAnchor='middle', fillColor=black))
    data=[['100','Manoj'],['101','Firosa']]
    for r,row in enumerate(data):
        for c,v in enumerate(row):
            fill = HexColor('#fff2cc') if c==0 else white
            d.add(Rect(20+c*50, 144-r*16, 50, 16, fillColor=fill, strokeColor=GREY, strokeWidth=0.5))
            d.add(String(45+c*50, 149-r*16, v, fontSize=7, textAnchor='middle', fillColor=black))
    d.add(String(45, 112, 'primary key', fontSize=6.6, textAnchor='middle', fillColor=RED))
    # Borrow table
    d.add(String(250, 182, 'Borrow table', fontSize=8, textAnchor='middle', fillColor=BLUE))
    heads2=['AdmNo','BookNo']
    for i,h in enumerate(heads2):
        d.add(Rect(200+i*60, 160, 60, 16, fillColor=HDR, strokeColor=GREY, strokeWidth=0.6))
        d.add(String(230+i*60, 165, h, fontSize=7, textAnchor='middle', fillColor=black))
    data2=[['101','2222'],['100','3333'],['101','1111']]
    for r,row in enumerate(data2):
        for c,v in enumerate(row):
            fill = HexColor('#ffe0d6') if c==0 else white
            d.add(Rect(200+c*60, 144-r*16, 60, 16, fillColor=fill, strokeColor=GREY, strokeWidth=0.5))
            d.add(String(230+c*60, 149-r*16, v, fontSize=7, textAnchor='middle', fillColor=black))
    d.add(String(230, 92, 'foreign key', fontSize=6.6, textAnchor='middle', fillColor=ORANGE))
    # arrow foreign -> primary
    d.add(Line(200, 120, 70, 120, strokeColor=RED, strokeWidth=1.2))
    d.add(Polygon([70,120,78,124,78,116], fillColor=RED, strokeColor=None))
    d.add(String(170, 70, 'One-to-many: one student \u2192 many borrowings', fontSize=7.6, textAnchor='middle', fillColor=black))
    d.add(String(170, 56, '(linked by the foreign key AdmNo)', fontSize=6.8, textAnchor='middle', fillColor=GREY))
    return d

save(hierarchy(), 'ic9_hierarchy')
save(keys(), 'ic9_keys')
