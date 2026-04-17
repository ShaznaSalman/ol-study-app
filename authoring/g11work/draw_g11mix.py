# -*- coding: utf-8 -*-
"""Original diagrams for G11 Science Ch3 (Mixtures)."""
import os
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/Shazna Salman/OneDrive/Desktop/OL classes/ol-app/authoring/g11work/figs/figs_g11c3/"
os.makedirs(OUT, exist_ok=True)
GREY = HexColor('#555555')

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def tower():
    d = Drawing(350, 230)
    d.add(Rect(110, 20, 60, 190, fillColor=HexColor('#eef2f6'), strokeColor=GREY, strokeWidth=1.3))
    fr = [("refinery gases", "below 25 °C", 200), ("petrol", "40–75 °C", 175), ("naphtha", "75–150 °C", 150),
          ("kerosene", "150–240 °C", 125), ("diesel", "220–250 °C", 100), ("lubricating oil", "250–300 °C", 75)]
    for name, bp, y in fr:
        d.add(Line(170, y, 200, y, strokeColor=GREY, strokeWidth=1.2))
        d.add(String(205, y - 3, name, fontSize=11, fontName='Helvetica', fillColor=black))
        d.add(String(285, y - 3, bp, fontSize=9.5, fillColor=HexColor('#333333')))
        d.add(Line(112, y, 168, y, strokeColor=HexColor('#c9d3dd'), strokeWidth=0.8))
    d.add(String(140, 32, 'bitumen', fontSize=10, textAnchor='middle', fillColor=black))
    d.add(Polygon([60, 40, 110, 40, 110, 52, 60, 52], fillColor=HexColor('#f2c48d'), strokeColor=GREY))
    d.add(String(48, 58, 'heated crude oil', fontSize=10, fillColor=black))
    d.add(String(20, 205, 'cooler (top)', fontSize=10, fillColor=HexColor('#2f6fb0')))
    d.add(String(20, 25, 'hotter (bottom)', fontSize=10, fillColor=HexColor('#c0352b')))
    d.add(String(165, 6, 'Fractional distillation of crude oil: lower boiling point leaves higher up', fontSize=9, textAnchor='middle', fillColor=black))
    return d

def saltern():
    d = Drawing(330, 120)
    tanks = [(15, 110, 'large shallow tanks', '~2x: CaCO3'), (135, 90, 'medium tanks', '~4x: CaSO4'), (235, 80, 'small tanks', '~10x: NaCl')]
    for x, w, n, s in tanks:
        d.add(Rect(x, 45, w, 30, fillColor=HexColor('#bfe0f2'), strokeColor=GREY, strokeWidth=1.1))
        d.add(String(x + w / 2, 82, n, fontSize=10, textAnchor='middle', fillColor=black))
        d.add(String(x + w / 2, 30, s, fontSize=10.5, textAnchor='middle', fillColor=HexColor('#1f4e79')))
    for x in (125, 225):
        d.add(Line(x, 60, x + 10, 60, strokeColor=GREY, strokeWidth=1.5))
        d.add(Polygon([x + 10, 63, x + 10, 57, x + 14, 60], fillColor=GREY, strokeColor=None))
    d.add(String(165, 8, 'Sea water concentrates by evaporation; salts crystallise in order. Bittern left: MgCl2, MgSO4', fontSize=8.4, textAnchor='middle', fillColor=black))
    return d

save(tower(), 'g11c3_tower')
save(saltern(), 'g11c3_saltern')
