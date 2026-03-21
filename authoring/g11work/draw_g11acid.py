# -*- coding: utf-8 -*-
"""pH scale diagram for G11 Science Ch7 (original)."""
import os
from reportlab.graphics.shapes import Drawing, Rect, String, Line
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c7') + '/'
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica'
COL = ['#d7191c', '#e8432a', '#f46d43', '#fb8d3c', '#fdae61', '#fed976', '#e6f598', '#9ad16a',
       '#66bd63', '#3dad8f', '#2b83ba', '#3a63b2', '#4b44a8', '#5e2f9e', '#6a1b9a']

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def ph():
    d = Drawing(345, 140)
    w = 22
    for i, c in enumerate(COL):
        x = 8 + i * w
        d.add(Rect(x, 70, w, 28, fillColor=HexColor(c), strokeColor=HexColor('#ffffff'), strokeWidth=0.5))
        d.add(String(x + w / 2, 79, str(i), fontName='Helvetica-Bold', fontSize=10, textAnchor='middle', fillColor=HexColor('#ffffff') if i not in (5, 6, 7) else black))
    d.add(String(8, 110, 'more acidic', fontName=F, fontSize=10, fillColor=HexColor('#d7191c')))
    d.add(String(338, 110, 'more basic (alkaline)', fontName=F, fontSize=10, textAnchor='end', fillColor=HexColor('#4b44a8')))
    d.add(String(8 + 7.5 * w, 110, 'neutral', fontName=F, fontSize=10, textAnchor='middle', fillColor=black))
    ex = [(1, 'battery acid'), (2, 'lime juice'), (3, 'vinegar'), (7, 'pure water'), (10, 'soap'), (13, 'NaOH')]
    for v, t in ex:
        x = 8 + v * w + w / 2
        d.add(Line(x, 70, x, 52, strokeColor=HexColor('#555555'), strokeWidth=0.8))
        d.add(String(x, 40 - (12 if v in (2, 10) else 0), t, fontName=F, fontSize=9, textAnchor='middle', fillColor=black))
    d.add(String(172, 6, 'pH < 7 acidic, pH = 7 neutral, pH > 7 basic', fontName=F, fontSize=9.5, textAnchor='middle', fillColor=black))
    return d

save(ph(), 'g11c7_ph')
