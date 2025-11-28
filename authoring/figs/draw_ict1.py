# -*- coding: utf-8 -*-
"""Original diagrams for G10 ICT Chapter 1."""
import os
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs_ict1/"
os.makedirs(OUT, exist_ok=True)
BLUE=HexColor('#2f6fb0'); GREEN=HexColor('#1f7a3d'); GREY=HexColor('#555555'); ORANGE=HexColor('#b5651d'); TEAL=HexColor('#0e6b6b'); PUR=HexColor('#7a3b8f')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow(d, x1, y1, x2, y2, col, w=2.4, head=9):
    import math
    d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=w)); a=math.atan2(y2-y1,x2-x1)
    for s in (0.4,-0.4):
        d.add(Line(x2,y2,x2-head*math.cos(a-s),y2-head*math.sin(a-s),strokeColor=col,strokeWidth=w))

# 1. Information system flow
def infosystem():
    d = Drawing(340, 160)
    def box(x, t, col):
        d.add(Rect(x, 80, 74, 36, rx=5, ry=5, fillColor=col, strokeColor=None))
        d.add(String(x+37, 93, t, fontSize=10, textAnchor='middle', fillColor=white))
    box(20, 'INPUT', BLUE); box(133, 'PROCESS', GREEN); box(246, 'OUTPUT', ORANGE)
    arrow(d, 94, 98, 133, 98, GREY); arrow(d, 207, 98, 246, 98, GREY)
    d.add(String(57, 70, '(data)', fontSize=7.4, textAnchor='middle', fillColor=black))
    d.add(String(283, 70, '(information)', fontSize=7.4, textAnchor='middle', fillColor=black))
    # store below process
    d.add(Rect(133, 28, 74, 30, rx=5, ry=5, fillColor=PUR, strokeColor=None))
    d.add(String(170, 38, 'STORE', fontSize=9.5, textAnchor='middle', fillColor=white))
    arrow(d, 170, 80, 170, 58, GREY, w=1.6, head=6); arrow(d, 162, 58, 162, 80, GREY, w=1.6, head=6)
    d.add(String(170, 140, 'An information system: data \u2192 information', fontSize=9, textAnchor='middle', fillColor=black))
    return d

# 2. Computer generations
def generations():
    rows = [('1st','1940\u201356','Vacuum tubes', HexColor('#c0352b')),
            ('2nd','1956\u201363','Transistors', HexColor('#b5651d')),
            ('3rd','1964\u201375','Integrated Circuits (IC)', HexColor('#1f7a3d')),
            ('4th','1975\u201389','Microprocessor', HexColor('#2f6fb0')),
            ('5th','1989\u2013now','ULSI, Internet, AI', HexColor('#7a3b8f'))]
    d = Drawing(340, 200); y0=165; h=28; gap=4
    for i,(g,yr,hw,col) in enumerate(rows):
        y=y0-i*(h+gap)
        d.add(Rect(14, y, 40, h, fillColor=col, strokeColor=white, strokeWidth=0.6))
        d.add(String(34, y+10, g, fontSize=9.5, textAnchor='middle', fillColor=white))
        d.add(Rect(56, y, 64, h, fillColor=HexColor('#eef3f7'), strokeColor=white, strokeWidth=0.6))
        d.add(String(88, y+10, yr, fontSize=8, textAnchor='middle', fillColor=black))
        d.add(Rect(122, y, 204, h, fillColor=HexColor('#f4f6f8'), strokeColor=white, strokeWidth=0.6))
        d.add(String(130, y+10, hw, fontSize=8.4, textAnchor='start', fillColor=black))
    d.add(String(170, 10, 'Five generations of computers (key hardware)', fontSize=8.4, textAnchor='middle', fillColor=black))
    return d

save(infosystem(), 'ic1_system')
save(generations(), 'ic1_generations')
