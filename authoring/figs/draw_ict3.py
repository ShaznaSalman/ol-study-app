# -*- coding: utf-8 -*-
"""Original diagrams for G10 ICT Chapter 3."""
import os
from reportlab.graphics.shapes import Drawing, Line, Rect, String
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs_ict3/"
os.makedirs(OUT, exist_ok=True)
TEAL=HexColor('#0e6b6b'); GREY=HexColor('#555555'); LBL=HexColor('#eef3f7')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

# 1. Number bases table 0-15
def bases():
    d = Drawing(330, 300)
    cols = ['Dec','Binary','Oct','Hex']; cw=[50,100,50,50]; x0=40
    rows = []
    for n in range(16):
        rows.append([str(n), format(n,'04b'), format(n,'o'), format(n,'X')])
    rh=16; y0=300-rh-6
    # header
    x=x0
    for i,c in enumerate(cols):
        d.add(Rect(x, y0, cw[i], rh, fillColor=TEAL, strokeColor=white, strokeWidth=0.6))
        d.add(String(x+cw[i]/2, y0+5, c, fontSize=8.5, textAnchor='middle', fillColor=white))
        x+=cw[i]
    for r,row in enumerate(rows):
        y=y0-(r+1)*rh; x=x0
        bg = LBL if r%2==0 else white
        for i,val in enumerate(row):
            d.add(Rect(x, y, cw[i], rh, fillColor=bg, strokeColor=HexColor('#dddddd'), strokeWidth=0.4))
            d.add(String(x+cw[i]/2, y+5, val, fontSize=8, textAnchor='middle', fillColor=black))
            x+=cw[i]
    d.add(String(165, 6, 'Decimal \u2013 Binary \u2013 Octal \u2013 Hex (0 to 15)', fontSize=8.4, textAnchor='middle', fillColor=black))
    return d

# 2. Storage units ladder
def storage():
    units = [('Bit','1 or 0'),('Nibble','4 bits'),('Byte','8 bits'),('KB','1024 bytes'),
             ('MB','1024 KB'),('GB','1024 MB'),('TB','1024 GB')]
    d = Drawing(300, 220); h=24; gap=3; y0=220-h-4
    for i,(u,v) in enumerate(units):
        y=y0-i*(h+gap); w=90+i*22; x=(300-w)/2
        shade=HexColor('#%02x%02x%02x'%(14+i*12,107-i*4,107))
        d.add(Rect(x,y,w,h,rx=3,ry=3,fillColor=shade,strokeColor=white,strokeWidth=0.6))
        d.add(String(x+w/2, y+h/2-3, '%s  =  %s'%(u,v), fontSize=8.4, textAnchor='middle', fillColor=white))
    d.add(String(150, 6, 'Storage units (small \u2192 large)', fontSize=8.4, textAnchor='middle', fillColor=black))
    return d

save(bases(), 'ic3_bases')
save(storage(), 'ic3_storage')
