# -*- coding: utf-8 -*-
"""Original diagrams for G10 ICT Chapter 8 (presentations)."""
import os
from reportlab.graphics.shapes import Drawing, Line, Rect, String
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs_ict8/"
os.makedirs(OUT, exist_ok=True)
GREY=HexColor('#555555'); BLUE=HexColor('#2f6fb0'); GREEN=HexColor('#1f7a3d'); ORANGE=HexColor('#b5651d'); HDR=HexColor('#d9e6ef'); PUR=HexColor('#7a3b8f')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def interface():
    d = Drawing(360, 230)
    # window
    d.add(Rect(16, 20, 328, 190, fillColor=white, strokeColor=GREY, strokeWidth=1.2))
    # ribbon
    d.add(Rect(16, 192, 328, 18, fillColor=HDR, strokeColor=GREY, strokeWidth=0.6))
    d.add(String(180, 198, 'Ribbon (tabs: Home, Insert, Design \u2026)', fontSize=7.5, textAnchor='middle', fillColor=black))
    # slide pane (left)
    d.add(Rect(20, 50, 56, 138, fillColor=HexColor('#eef3f7'), strokeColor=GREY, strokeWidth=0.6))
    for i in range(4):
        d.add(Rect(26, 170-i*32, 44, 24, fillColor=white, strokeColor=GREY, strokeWidth=0.5))
    d.add(String(48, 40, 'Slide pane', fontSize=6.6, textAnchor='middle', fillColor=GREEN))
    # workspace (centre)
    d.add(Rect(84, 72, 190, 116, fillColor=white, strokeColor=BLUE, strokeWidth=1))
    d.add(String(179, 150, 'WORKSPACE', fontSize=9, textAnchor='middle', fillColor=BLUE))
    d.add(String(179, 136, '(build the current slide)', fontSize=6.6, textAnchor='middle', fillColor=black))
    # task pane (right)
    d.add(Rect(282, 72, 56, 116, fillColor=HexColor('#f4eef7'), strokeColor=GREY, strokeWidth=0.6))
    d.add(String(310, 150, 'Task', fontSize=6.6, textAnchor='middle', fillColor=PUR))
    d.add(String(310, 142, 'pane', fontSize=6.6, textAnchor='middle', fillColor=PUR))
    # notes pane (bottom)
    d.add(Rect(84, 50, 190, 18, fillColor=HexColor('#fff2cc'), strokeColor=GREY, strokeWidth=0.6))
    d.add(String(179, 56, 'Notes pane (hidden from audience)', fontSize=6.6, textAnchor='middle', fillColor=ORANGE))
    # status bar
    d.add(Rect(16, 20, 328, 14, fillColor=HexColor('#e8eef3'), strokeColor=GREY, strokeWidth=0.6))
    d.add(String(180, 24, 'Status bar (slide number, total slides)', fontSize=6.6, textAnchor='middle', fillColor=black))
    d.add(String(180, 6, 'The presentation workspace', fontSize=8, textAnchor='middle', fillColor=black))
    return d

def views():
    d = Drawing(300, 140)
    items = [('Normal','create & edit a slide', GREEN),
             ('Slide Sorter','reorder mini slides', BLUE),
             ('Reading','read text clearly', ORANGE),
             ('Slide Show','full screen (F5) for the audience', PUR)]
    for i,(t,desc,col) in enumerate(items):
        y=108-i*26
        d.add(Rect(24, y, 90, 20, rx=3, ry=3, fillColor=col, strokeColor=None))
        d.add(String(69, y+6, t, fontSize=8, textAnchor='middle', fillColor=white))
        d.add(String(122, y+6, desc, fontSize=7.6, textAnchor='start', fillColor=black))
    d.add(String(150, 8, 'The four views', fontSize=8.4, textAnchor='middle', fillColor=black))
    return d

save(interface(), 'ic8_interface')
save(views(), 'ic8_views')
