# -*- coding: utf-8 -*-
"""Original diagrams for Chapter 13 (Classification of Organisms)."""
import os
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs13/"
os.makedirs(OUT, exist_ok=True)
TEAL=HexColor('#0e6b6b'); BLUE=HexColor('#2f4b8f'); GREEN=HexColor('#1f7a3d'); BROWN=HexColor('#8a5a2b'); GREY=HexColor('#555555'); PUR=HexColor('#7a3b8f')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def box(d, x, y, w, h, text, fill, fs=8.2, tcol=white):
    d.add(Rect(x, y, w, h, rx=3, ry=3, fillColor=fill, strokeColor=None))
    d.add(String(x+w/2, y+h/2-fs*0.35, text, fontSize=fs, textAnchor='middle', fillColor=tcol))

# 1. Taxonomic hierarchy ladder
def hierarchy():
    levels = ['Domain','Kingdom','Phylum / Division','Class','Order','Family','Genus','Species']
    d = Drawing(300, 250)
    n=len(levels); h=24; gap=4; y0=250-h
    import math
    for i,lv in enumerate(levels):
        y = y0 - i*(h+gap)
        w = 240 - i*22
        x = (300-w)/2
        shade = HexColor('#%02x%02x%02x' % (14+i*18, 107-i*6, 107-i*6))
        box(d, x, y, w, h, lv, shade, fs=8.4)
    d.add(String(150, 4, 'Broadest (Domain) \u2192 most specific (Species)', fontSize=7.8, textAnchor='middle', fillColor=black))
    return d

# 2. Plant classification tree
def plant_tree():
    d = Drawing(340, 210)
    box(d, 120, 182, 100, 22, 'Kingdom Plantae', GREEN)
    # two branches
    d.add(Line(170, 182, 80, 158, strokeColor=GREY, strokeWidth=1))
    d.add(Line(170, 182, 260, 158, strokeColor=GREY, strokeWidth=1))
    box(d, 20, 136, 120, 22, 'Non-flowering', BROWN, fs=8)
    box(d, 210, 136, 110, 22, 'Flowering', GREEN, fs=8)
    # non-flowering -> seedless / seeded
    d.add(Line(55, 136, 35, 112, strokeColor=GREY, strokeWidth=1))
    d.add(Line(95, 136, 120, 112, strokeColor=GREY, strokeWidth=1))
    box(d, 2, 90, 76, 22, 'Seedless', HexColor('#7a3b8f'), fs=7.4)
    box(d, 92, 90, 96, 22, 'Gymnosperms', HexColor('#7a3b8f'), fs=7.4)
    d.add(String(40, 80, '(ferns, Selaginella)', fontSize=6.2, textAnchor='middle', fillColor=black))
    d.add(String(140, 80, '(Cycas, Pinus)', fontSize=6.2, textAnchor='middle', fillColor=black))
    # flowering -> monocot / dicot
    d.add(Line(245, 136, 225, 112, strokeColor=GREY, strokeWidth=1))
    d.add(Line(285, 136, 305, 112, strokeColor=GREY, strokeWidth=1))
    box(d, 192, 90, 70, 22, 'Monocots', BLUE, fs=7.6)
    box(d, 272, 90, 66, 22, 'Dicots', BLUE, fs=7.6)
    d.add(String(227, 80, '(paddy, coconut)', fontSize=6.2, textAnchor='middle', fillColor=black))
    d.add(String(305, 80, '(mango, jak)', fontSize=6.2, textAnchor='middle', fillColor=black))
    d.add(String(170, 60, 'Angiosperms = covered seeds (fruit); Gymnosperms = naked seeds', fontSize=6.8, textAnchor='middle', fillColor=GREEN))
    return d

# 3. Animal classification tree
def animal_tree():
    d = Drawing(340, 230)
    box(d, 120, 204, 100, 22, 'Kingdom Animalia', HexColor('#b5651d'))
    d.add(Line(150, 204, 70, 180, strokeColor=GREY, strokeWidth=1))
    d.add(Line(190, 204, 270, 180, strokeColor=GREY, strokeWidth=1))
    box(d, 12, 158, 116, 22, 'Invertebrates', PUR, fs=8)
    box(d, 210, 158, 118, 22, 'Vertebrates', TEAL, fs=8)
    d.add(String(70, 148, '(no vertebral column)', fontSize=6.2, textAnchor='middle', fillColor=black))
    d.add(String(269, 148, '(with vertebral column)', fontSize=6.2, textAnchor='middle', fillColor=black))
    inv = ['Cnidaria','Annelida','Mollusca','Arthropoda','Echinodermata']
    for i,p in enumerate(inv):
        d.add(String(20, 128-i*13, '\u2022 '+p, fontSize=7, fillColor=black))
    ver = ['Pisces (fish)','Amphibia','Reptilia','Aves (birds)','Mammalia']
    for i,p in enumerate(ver):
        d.add(String(214, 128-i*13, '\u2022 '+p, fontSize=7, fillColor=black))
    d.add(String(170, 44, '5 invertebrate phyla  \u2022  5 vertebrate classes', fontSize=7, textAnchor='middle', fillColor=TEAL))
    return d

save(hierarchy(), 'cl_hierarchy')
save(plant_tree(), 'cl_plants')
save(animal_tree(), 'cl_animals')
