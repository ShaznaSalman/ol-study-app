# -*- coding: utf-8 -*-
"""Structural formula diagrams for G11 Science Ch14 (original)."""
import os
from reportlab.graphics.shapes import Drawing, Line, String
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c14') + '/'
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica-Bold'

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def atom(d, x, y, t, col=black):
    d.add(String(x, y - 4, t, fontName=F, fontSize=12, textAnchor='middle', fillColor=col))

def bond(d, x1, y1, x2, y2, double=False):
    if double:
        d.add(Line(x1, y1 + 3, x2, y2 + 3, strokeColor=black, strokeWidth=1.3)); d.add(Line(x1, y1 - 3, x2, y2 - 3, strokeColor=black, strokeWidth=1.3))
    else:
        d.add(Line(x1, y1, x2, y2, strokeColor=black, strokeWidth=1.3))

def carbon_with_h(d, x, y, up=True, down=True, left=False, right=False):
    atom(d, x, y, 'C')
    if up: bond(d, x, y + 8, x, y + 22); atom(d, x, y + 30, 'H')
    if down: bond(d, x, y - 8, x, y - 22); atom(d, x, y - 30, 'H')
    if left: bond(d, x - 8, y, x - 22, y); atom(d, x - 30, y, 'H')
    if right: bond(d, x + 8, y, x + 22, y); atom(d, x + 30, y, 'H')

def structures():
    d = Drawing(350, 150)
    carbon_with_h(d, 45, 80, left=True, right=True)
    d.add(String(45, 20, 'methane CH4', fontName='Helvetica', fontSize=9.5, textAnchor='middle', fillColor=black))
    carbon_with_h(d, 140, 80, left=True); bond(d, 148, 80, 170, 80); carbon_with_h(d, 178, 80, right=True)
    d.add(String(160, 20, 'ethane C2H6', fontName='Helvetica', fontSize=9.5, textAnchor='middle', fillColor=black))
    atom(d, 270, 80, 'C'); atom(d, 310, 80, 'C'); bond(d, 278, 80, 302, 80, double=True)
    for x, s in ((270, -1), (310, 1)):
        bond(d, x + 5 * s, 86, x + 16 * s, 102); atom(d, x + 22 * s, 108, 'H')
        bond(d, x + 5 * s, 74, x + 16 * s, 58); atom(d, x + 22 * s, 52, 'H')
    d.add(String(290, 20, 'ethene C2H4 (C=C)', fontName='Helvetica', fontSize=9.5, textAnchor='middle', fillColor=black))
    d.add(String(175, 138, 'Alkanes: single bonds only    Alkenes: a C=C double bond', fontName='Helvetica', fontSize=9.5, textAnchor='middle', fillColor=HexColor('#1f4e79')))
    return d

def polymer():
    d = Drawing(350, 90)
    d.add(String(50, 45, 'n  CH2=CH2', fontName=F, fontSize=12, textAnchor='middle', fillColor=black))
    d.add(String(110, 45, '→', fontName=F, fontSize=14, textAnchor='middle', fillColor=black))
    d.add(String(210, 45, '—( CH2 — CH2 )n—', fontName=F, fontSize=12, textAnchor='middle', fillColor=black))
    d.add(String(50, 18, 'ethene (monomer)', fontName='Helvetica', fontSize=9.5, textAnchor='middle', fillColor=black))
    d.add(String(210, 18, 'polythene (polymer)', fontName='Helvetica', fontSize=9.5, textAnchor='middle', fillColor=black))
    d.add(String(310, 45, 'repeating', fontName='Helvetica', fontSize=9.5, textAnchor='middle', fillColor=HexColor('#c0352b')))
    d.add(String(310, 32, 'unit -CH2-CH2-', fontName='Helvetica', fontSize=9.5, textAnchor='middle', fillColor=HexColor('#c0352b')))
    return d

save(structures(), 'g11c14_structures'); save(polymer(), 'g11c14_polymer')
