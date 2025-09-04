# -*- coding: utf-8 -*-
"""Logic-gate circuit drawings (original) for the G10 ICT term paper."""
import os
from reportlab.graphics.shapes import Drawing, Line, String, Path, Circle, Rect
from reportlab.lib.colors import black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_ict_term')
os.makedirs(OUT, exist_ok=True)

def save(d, name):
    tmp = os.path.join(OUT, name + '.pdf'); renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=220).save(os.path.join(OUT, name + '.png')); doc.close(); os.remove(tmp)

def and_gate(d, x, y, w=34, h=28):
    p = Path(strokeColor=black, strokeWidth=1.3, fillColor=white)
    p.moveTo(x, y); p.lineTo(x + w*0.5, y)
    p.curveTo(x + w*1.05, y, x + w*1.05, y + h, x + w*0.5, y + h)
    p.lineTo(x, y + h); p.closePath(); d.add(p)
    return (x + w*0.92, y + h/2)

def or_gate(d, x, y, w=36, h=28):
    p = Path(strokeColor=black, strokeWidth=1.3, fillColor=white)
    p.moveTo(x, y); p.curveTo(x + w*0.55, y, x + w*0.9, y + h*0.3, x + w, y + h/2)
    p.curveTo(x + w*0.9, y + h*0.7, x + w*0.55, y + h, x, y + h)
    p.curveTo(x + w*0.25, y + h*0.7, x + w*0.25, y + h*0.3, x, y); p.closePath(); d.add(p)
    return (x + w, y + h/2)

def not_gate(d, x, y, w=24, h=22):
    p = Path(strokeColor=black, strokeWidth=1.3, fillColor=white)
    p.moveTo(x, y); p.lineTo(x + w, y + h/2); p.lineTo(x, y + h); p.closePath(); d.add(p)
    d.add(Circle(x + w + 3.5, y + h/2, 3.5, strokeColor=black, strokeWidth=1.2, fillColor=white))
    return (x + w + 7, y + h/2)

def wire(d, pts):
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        d.add(Line(x1, y1, x2, y2, strokeColor=black, strokeWidth=1.2))

def label(d, x, y, t, anchor='end'):
    d.add(String(x, y - 3.5, t, fontName='Helvetica-Oblique', fontSize=10, textAnchor=anchor))

def single_and():               # 2021 Q39
    d = Drawing(150, 50)
    ox, oy = and_gate(d, 50, 11)                       # inputs at y=18 and y=32
    wire(d, [(20, 32), (50, 32)]); wire(d, [(20, 18), (50, 18)]); wire(d, [(ox, oy), (ox + 25, oy)])
    label(d, 17, 32, 'A'); label(d, 17, 18, 'B'); label(d, ox + 28, oy, 'Q', 'start')
    return d

def circuit_2019_q40():         # Y = A.X' + X.B
    d = Drawing(260, 120)
    # top AND at y=66 (inputs 87, 73); bottom AND at y=14 (inputs 35, 21); OR at y=40 (inputs 61, 47)
    nx, ny = not_gate(d, 56, 62)                       # NOT centre y=73
    a1 = and_gate(d, 110, 66); a2 = and_gate(d, 110, 14); o = or_gate(d, 180, 40)
    wire(d, [(20, 87), (110, 87)]); label(d, 17, 87, 'A')
    wire(d, [(20, 73), (56, 73)]); label(d, 17, 73, 'X')
    wire(d, [(nx, ny), (110, 73)])
    wire(d, [(38, 73), (38, 35), (110, 35)]); d.add(Circle(38, 73, 2, fillColor=black, strokeColor=black))
    wire(d, [(20, 21), (110, 21)]); label(d, 17, 21, 'B')
    wire(d, [(a1[0], a1[1]), (165, a1[1]), (165, 61), (186, 61)])
    wire(d, [(a2[0], a2[1]), (165, a2[1]), (165, 47), (186, 47)])
    wire(d, [(o[0], o[1]), (o[0] + 22, o[1])]); label(d, o[0] + 25, o[1], 'Y', 'start')
    return d

def circuit_2020_q1iv():        # Output = (A.B) . (B + A)
    d = Drawing(280, 120)
    a1 = and_gate(d, 90, 66); o1 = or_gate(d, 90, 14); a2 = and_gate(d, 170, 40)
    wire(d, [(20, 87), (90, 87)]); label(d, 17, 87, 'A')
    wire(d, [(20, 73), (90, 73)]); label(d, 17, 73, 'B')
    wire(d, [(55, 73), (55, 35), (96, 35)]); d.add(Circle(55, 73, 2, fillColor=black, strokeColor=black))
    wire(d, [(20, 21), (96, 21)]); label(d, 17, 21, 'A')
    wire(d, [(a1[0], a1[1]), (155, a1[1]), (155, 61), (170, 61)])
    wire(d, [(o1[0], o1[1]), (155, o1[1]), (155, 47), (170, 47)])
    wire(d, [(a2[0], a2[1]), (a2[0] + 18, a2[1])]); label(d, a2[0] + 21, a2[1], 'Output', 'start')
    return d

def circuit_answer_F():         # F = A + (B . C')   (worked answer drawing)
    d = Drawing(260, 120)
    n = not_gate(d, 52, 10); a = and_gate(d, 110, 14); o = or_gate(d, 180, 50)
    wire(d, [(20, 71), (186, 71)]); label(d, 17, 71, 'A')
    wire(d, [(20, 35), (110, 35)]); label(d, 17, 35, 'B')
    wire(d, [(20, 21), (52, 21)]); label(d, 17, 21, 'C')
    wire(d, [(n[0], n[1]), (110, 21)])
    wire(d, [(a[0], a[1]), (165, a[1]), (165, 57), (186, 57)])
    wire(d, [(o[0], o[1]), (o[0] + 22, o[1])]); label(d, o[0] + 25, o[1], 'F', 'start')
    return d

if __name__ == '__main__':
    save(single_and(), 'and_gate'); save(circuit_2019_q40(), 'c2019q40')
    save(circuit_2020_q1iv(), 'c2020q1iv'); save(circuit_answer_F(), 'cF')
    print('wrote 4 figures to', OUT)
