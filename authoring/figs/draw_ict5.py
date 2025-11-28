# -*- coding: utf-8 -*-
"""Original diagrams for G10 ICT Chapter 5."""
import os
from reportlab.graphics.shapes import Drawing, Line, Rect, String
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs_ict5/"
os.makedirs(OUT, exist_ok=True)
GREY=HexColor('#555555'); BLUE=HexColor('#2f6fb0'); GREEN=HexColor('#1f7a3d'); ORANGE=HexColor('#b5651d'); TEAL=HexColor('#0e6b6b'); PUR=HexColor('#7a3b8f')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def box(d,x,y,w,h,t,col,fs=8,tc=white):
    d.add(Rect(x,y,w,h,rx=3,ry=3,fillColor=col,strokeColor=None))
    d.add(String(x+w/2,y+h/2-fs*0.35,t,fontSize=fs,textAnchor='middle',fillColor=tc))

# 1. Software classification tree
def software_tree():
    d = Drawing(360, 230)
    box(d, 140, 200, 90, 24, 'Software', HexColor('#333333'))
    d.add(Line(165, 200, 90, 176, strokeColor=GREY, strokeWidth=1))
    d.add(Line(205, 200, 275, 176, strokeColor=GREY, strokeWidth=1))
    box(d, 36, 154, 110, 22, 'System Software', BLUE, fs=8)
    box(d, 230, 154, 100, 22, 'Application', ORANGE, fs=8)
    d.add(String(280, 144, '(Word, Excel,', fontSize=6.6, textAnchor='middle', fillColor=black))
    d.add(String(280, 135, 'browsers, games)', fontSize=6.6, textAnchor='middle', fillColor=black))
    # system software children
    for i,(t,sub) in enumerate([('Operating System',''),('Utility Software','(anti-virus)'),('Language Translators','(compiler)')]):
        y=120-i*32
        d.add(Line(91,154,60,y+11,strokeColor=GREY,strokeWidth=0.8))
        box(d, 60, y, 150, 22, t, GREEN, fs=7.6)
        if sub: d.add(String(215, y+7, sub, fontSize=6.4, textAnchor='start', fillColor=black))
    d.add(String(180, 10, 'Classification of software', fontSize=8.4, textAnchor='middle', fillColor=black))
    return d

# 2. OS services
def os_services():
    d = Drawing(360, 210)
    box(d, 120, 182, 120, 24, 'Operating System', TEAL)
    d.add(String(180, 172, 'manages the computer', fontSize=7, textAnchor='middle', fillColor=black))
    d.add(String(85, 150, '1. Manage hardware:', fontSize=8, textAnchor='middle', fillColor=BLUE))
    hm = ['Process','Memory','Device','File','Security','Network']
    for i,t in enumerate(hm):
        x=20+(i%2)*95; y=128-(i//2)*26
        box(d, x, y, 88, 20, t+' mgmt', HexColor('#2f6fb0'), fs=7)
    d.add(String(285, 150, '2. User interface:', fontSize=8, textAnchor='middle', fillColor=ORANGE))
    box(d, 245, 120, 80, 20, 'CLI', PUR, fs=7.5)
    box(d, 245, 94, 80, 20, 'GUI (WIMP)', PUR, fs=7.5)
    d.add(String(285, 80, 'Windows, Icons,', fontSize=6.4, textAnchor='middle', fillColor=black))
    d.add(String(285, 71, 'Menus, Pointer', fontSize=6.4, textAnchor='middle', fillColor=black))
    d.add(String(180, 10, 'Services of an operating system', fontSize=8.4, textAnchor='middle', fillColor=black))
    return d

save(software_tree(), 'ic5_software')
save(os_services(), 'ic5_services')
