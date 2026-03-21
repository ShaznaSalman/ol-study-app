# -*- coding: utf-8 -*-
"""Original schematic diagrams for G11 Science Ch6 (Human Body Processes)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/Shazna Salman/OneDrive/Desktop/OL classes/ol-app/authoring/g11work/figs/figs_g11c6/"
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica'; GREY = HexColor('#555555')

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def box(d, x, y, w, h, text, fill, size=10.5, sub=None):
    d.add(Rect(x, y, w, h, rx=6, ry=6, fillColor=HexColor(fill), strokeColor=GREY, strokeWidth=1))
    d.add(String(x + w / 2, y + h / 2 + (3 if sub else -4), text, fontName='Helvetica-Bold', fontSize=size, textAnchor='middle', fillColor=black))
    if sub:
        d.add(String(x + w / 2, y + h / 2 - 10, sub, fontName=F, fontSize=9, textAnchor='middle', fillColor=black))

def arrow(d, x1, y1, x2, y2):
    d.add(Line(x1, y1, x2, y2, strokeColor=GREY, strokeWidth=1.3)); a = math.atan2(y2 - y1, x2 - x1)
    d.add(Polygon([x2, y2, x2 - 7 * math.cos(a - 0.4), y2 - 7 * math.sin(a - 0.4), x2 - 7 * math.cos(a + 0.4), y2 - 7 * math.sin(a + 0.4)], fillColor=GREY, strokeColor=None))

def digestion():
    d = Drawing(340, 230)
    rows = [("Mouth", "saliva: amylase  starch \u2192 maltose", '#fde2c4'),
            ("Stomach", "HCl + pepsin  protein \u2192 polypeptides", '#f8d0d0'),
            ("Duodenum", "bile (emulsifies fat); trypsin, amylase, lipase", '#fff2b3'),
            ("Ileum", "intestinal enzymes; absorption by villi", '#d8f0d0'),
            ("Large intestine", "absorbs water; faeces formed", '#d9e6f5')]
    y = 190
    for i, (n, t, c) in enumerate(rows):
        box(d, 10, y, 95, 30, n, c, 10)
        d.add(String(115, y + 11, t, fontName=F, fontSize=9.5, fillColor=black))
        if i < len(rows) - 1:
            arrow(d, 57, y, 57, y - 14)
        y -= 44
    return d

def circulation():
    d = Drawing(330, 210)
    box(d, 115, 150, 100, 36, "Lungs", '#d9e6f5')
    box(d, 115, 82, 100, 44, "Heart", '#f8d0d0', 11, "right side | left side")
    box(d, 115, 12, 100, 36, "Body", '#e8e8e8')
    arrow(d, 135, 126, 135, 150); d.add(String(128, 136, 'pulmonary artery', fontName=F, fontSize=8.5, textAnchor='end', fillColor=HexColor('#1f4e79')))
    arrow(d, 195, 150, 195, 126); d.add(String(202, 136, 'pulmonary veins', fontName=F, fontSize=8.5, fillColor=HexColor('#c0352b')))
    arrow(d, 195, 82, 195, 48); d.add(String(202, 62, 'aorta (oxygenated)', fontName=F, fontSize=8.5, fillColor=HexColor('#c0352b')))
    arrow(d, 135, 48, 135, 82); d.add(String(128, 62, 'vena cava (deoxygenated)', fontName=F, fontSize=8.5, textAnchor='end', fillColor=HexColor('#1f4e79')))
    d.add(String(165, 194, 'Double circulation: blood passes the heart twice per circuit', fontName=F, fontSize=9.5, textAnchor='middle', fillColor=black))
    return d

def reflex():
    d = Drawing(340, 90)
    items = [("stimulus", '#fff2b3'), ("receptor", '#fde2c4'), ("sensory\nneuron", '#d9e6f5'), ("relay neuron\n(spinal cord)", '#e8e8e8'),
             ("motor\nneuron", '#d9e6f5'), ("effector", '#d8f0d0')]
    w = 50; x = 4
    for i, (t, c) in enumerate(items):
        d.add(Rect(x, 30, w, 34, rx=5, ry=5, fillColor=HexColor(c), strokeColor=GREY, strokeWidth=0.9))
        parts = t.split('\n')
        for j, p in enumerate(parts):
            d.add(String(x + w / 2, 50 - j * 11 + (4 if len(parts) > 1 else -3), p, fontName=F, fontSize=8.3, textAnchor='middle', fillColor=black))
        if i < len(items) - 1:
            arrow(d, x + w, 47, x + w + 7, 47)
        x += w + 7
    d.add(String(170, 10, 'Reflex arc: e.g. stepping on a thorn \u2192 leg lifted', fontName=F, fontSize=9.5, textAnchor='middle', fillColor=black))
    return d

save(digestion(), 'g11c6_digestion'); save(circulation(), 'g11c6_circulation'); save(reflex(), 'g11c6_reflex')
