# -*- coding: utf-8 -*-
"""Original diagrams for G10 ICT Chapter 7 (spreadsheet)."""
import os
from reportlab.graphics.shapes import Drawing, Line, Rect, String
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs_ict7/"
os.makedirs(OUT, exist_ok=True)
GREY=HexColor('#555555'); BLUE=HexColor('#2f6fb0'); GREEN=HexColor('#1f7a3d'); HDR=HexColor('#d9e6ef'); ACT=HexColor('#fff2cc')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def worksheet():
    d = Drawing(360, 230)
    # name box + formula bar
    d.add(Rect(20, 198, 44, 18, fillColor=white, strokeColor=GREY, strokeWidth=1))
    d.add(String(42, 203, 'B3', fontSize=8, textAnchor='middle', fillColor=black))
    d.add(Rect(66, 198, 274, 18, fillColor=white, strokeColor=GREY, strokeWidth=1))
    d.add(String(72, 203, '=A3+C3', fontSize=8, textAnchor='start', fillColor=BLUE))
    d.add(String(42, 220, 'Name box', fontSize=6.6, textAnchor='middle', fillColor=GREEN))
    d.add(String(200, 220, 'Formula bar', fontSize=6.6, textAnchor='middle', fillColor=GREEN))
    # grid
    cols = ['','A','B','C','D','E']; cw=54; ch=20; x0=20; y0=180
    for c in range(6):
        for r in range(7):
            x=x0+c*cw if c>0 else x0; w = (26 if c==0 else cw)
            xx = x0 + (0 if c==0 else 26 + (c-1)*cw)
            fill = HDR if (r==0 or c==0) else white
            if c==2 and r==3: fill=ACT
            d.add(Rect(xx, y0-r*ch, (26 if c==0 else cw), ch, fillColor=fill, strokeColor=HexColor('#cccccc'), strokeWidth=0.5))
            if r==0 and c>0: d.add(String(xx+cw/2, y0-6, cols[c], fontSize=7.5, textAnchor='middle', fillColor=black))
            if c==0 and r>0: d.add(String(xx+13, y0-r*ch+6, str(r), fontSize=7.5, textAnchor='middle', fillColor=black))
    # active cell label
    d.add(String(26+1.5*cw, 60, 'active cell B3', fontSize=6.6, textAnchor='middle', fillColor=HexColor('#b5651d')))
    d.add(String(180, 8, 'A worksheet: columns (letters), rows (numbers), cells', fontSize=8, textAnchor='middle', fillColor=black))
    return d

def operators():
    d = Drawing(300, 150)
    rows = [('^','power (first)', HexColor('#c0352b')),
            ('*  /','multiply / divide', HexColor('#b5651d')),
            ('+  -','add / subtract (last)', HexColor('#1f7a3d'))]
    for i,(op,desc,col) in enumerate(rows):
        y=110-i*34
        d.add(Rect(30, y, 50, 26, rx=3, ry=3, fillColor=col, strokeColor=None))
        d.add(String(55, y+9, op, fontSize=11, textAnchor='middle', fillColor=white))
        d.add(String(95, y+9, desc, fontSize=9, textAnchor='start', fillColor=black))
    d.add(String(150, 18, 'Operator order (brackets first of all)', fontSize=8.4, textAnchor='middle', fillColor=black))
    return d

save(worksheet(), 'ic7_worksheet')
save(operators(), 'ic7_operators')
