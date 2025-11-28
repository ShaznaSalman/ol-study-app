# -*- coding: utf-8 -*-
"""Original, generic labelled cell diagrams for Chapter 6."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Ellipse, Circle, Polygon
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs6/"
os.makedirs(OUT, exist_ok=True)
MEM = HexColor('#2f4b8f'); CYTO = HexColor('#fdf3e3'); NUC = HexColor('#c9b3e6'); MITO = HexColor('#e2a3a3')
VAC = HexColor('#bfe0f2'); CHLORO = HexColor('#9cc77f'); WALL = HexColor('#7a9a3a'); GREY = HexColor('#555555')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def lbl(d, x, y, lx, ly, text, anchor='start'):
    d.add(Line(x, y, lx, ly, strokeColor=GREY, strokeWidth=0.6))
    d.add(Circle(x, y, 1.6, fillColor=GREY, strokeColor=None))
    d.add(String(lx+(2 if anchor=='start' else -2), ly-3, text, fontSize=8, textAnchor=anchor, fillColor=black))

def animal_cell():
    d = Drawing(300, 220)
    # irregular round membrane
    d.add(Ellipse(150, 115, 110, 85, fillColor=CYTO, strokeColor=MEM, strokeWidth=2.2))
    d.add(Ellipse(150, 118, 42, 34, fillColor=NUC, strokeColor=HexColor('#6a4ca0'), strokeWidth=1.2))  # nucleus
    d.add(Circle(158, 122, 8, fillColor=HexColor('#6a4ca0'), strokeColor=None))  # nucleolus
    for (mx, my, a) in [(95, 75, 20), (210, 150, -25), (110, 160, 40)]:
        d.add(Ellipse(mx, my, 16, 7, fillColor=MITO, strokeColor=HexColor('#a85c5c'), strokeWidth=0.8))
    for (rx, ry) in [(200, 95), (90, 120), (175, 70)]:
        d.add(Circle(rx, ry, 2.2, fillColor=black, strokeColor=None))
    lbl(d, 150, 170, 60, 205, 'plasma membrane', 'start')
    lbl(d, 150, 118, 250, 170, 'nucleus', 'start')
    lbl(d, 158, 122, 255, 150, 'nucleolus', 'start')
    lbl(d, 95, 75, 20, 45, 'mitochondrion', 'start')
    lbl(d, 150, 95, 250, 95, 'cytoplasm', 'start')
    lbl(d, 200, 95, 255, 115, 'ribosome', 'start')
    d.add(String(150, 12, 'Animal cell', fontSize=10, textAnchor='middle', fillColor=black, fontName='Helvetica-Bold'))
    return d

def plant_cell():
    d = Drawing(300, 230)
    d.add(Rect(35, 35, 230, 160, rx=10, ry=10, fillColor=WALL, strokeColor=HexColor('#5f7a2a'), strokeWidth=2))   # cell wall
    d.add(Rect(42, 42, 216, 146, rx=8, ry=8, fillColor=CYTO, strokeColor=MEM, strokeWidth=1.6))                   # membrane + cytoplasm
    d.add(Rect(70, 62, 160, 105, rx=8, ry=8, fillColor=VAC, strokeColor=HexColor('#6fb0d6'), strokeWidth=1))      # large vacuole
    d.add(Ellipse(80, 150, 30, 22, fillColor=NUC, strokeColor=HexColor('#6a4ca0'), strokeWidth=1.1))              # nucleus
    for (cx, cy) in [(210, 60), (60, 70), (235, 120)]:
        d.add(Ellipse(cx, cy, 10, 6, fillColor=CHLORO, strokeColor=HexColor('#5f7a2a'), strokeWidth=0.8))
    lbl(d, 150, 195, 150, 222, 'cell wall', 'middle')
    lbl(d, 258, 150, 285, 165, 'plasma membrane', 'end')
    lbl(d, 150, 115, 150, 100, 'large vacuole', 'middle')
    lbl(d, 80, 150, 20, 205, 'nucleus', 'start')
    lbl(d, 210, 60, 255, 40, 'chloroplast', 'start')
    d.add(String(150, 14, 'Plant cell', fontSize=10, textAnchor='middle', fillColor=black, fontName='Helvetica-Bold'))
    return d

def mitosis_meiosis():
    d = Drawing(320, 190)
    def cell(cx, cy, r, text, fill=CYTO):
        d.add(Circle(cx, cy, r, fillColor=fill, strokeColor=MEM, strokeWidth=1.2))
        d.add(String(cx, cy-3, text, fontSize=8, textAnchor='middle', fillColor=black, fontName='Helvetica-Bold'))
    def arrow(x1, y1, x2, y2):
        d.add(Line(x1, y1, x2, y2, strokeColor=GREY, strokeWidth=1))
        a = math.atan2(y2-y1, x2-x1)
        for s in (0.4, -0.4):
            d.add(Line(x2, y2, x2-6*math.cos(a-s), y2-6*math.sin(a-s), strokeColor=GREY, strokeWidth=1))
    # Mitosis (top)
    d.add(String(10, 165, 'MITOSIS', fontSize=9, fillColor=HexColor('#1f7a3d'), fontName='Helvetica-Bold'))
    cell(60, 140, 20, '2n'); arrow(82, 140, 120, 140)
    cell(150, 155, 15, '2n'); cell(150, 125, 15, '2n')
    d.add(String(230, 140, '2 identical cells (same 2n)', fontSize=7.5, fillColor=black))
    # Meiosis (bottom)
    d.add(String(10, 80, 'MEIOSIS', fontSize=9, fillColor=HexColor('#7a3b8f'), fontName='Helvetica-Bold'))
    cell(60, 50, 20, '2n'); arrow(82, 50, 118, 50)
    for yy in (72, 50, 28, 6):
        cell(150, yy, 11, 'n', VAC)
    d.add(String(230, 50, '4 cells, half (n)', fontSize=7.5, fillColor=black))
    d.add(String(160, 185, 'Mitosis keeps 2n (2 cells);  Meiosis halves to n (4 cells)', fontSize=7.8, textAnchor='middle', fillColor=black))
    return d

save(animal_cell(), 'cell_animal')
save(plant_cell(), 'cell_plant')
save(mitosis_meiosis(), 'cell_division')
