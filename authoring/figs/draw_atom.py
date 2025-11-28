# -*- coding: utf-8 -*-
"""Original diagrams for Chapter 3 (Structure of Matter)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Circle, String, Rect, Polygon
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs3/"
os.makedirs(OUT, exist_ok=True)
NUC = HexColor('#c0352b'); SH = HexColor('#555555'); EL = HexColor('#1f6fd6')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def _electrons(d, cx, cy, r, n):
    for k in range(n):
        a = math.pi/2 + 2*math.pi*k/n
        ex, ey = cx + r*math.cos(a), cy + r*math.sin(a)
        d.add(Circle(ex, ey, 3.2, fillColor=EL, strokeColor=white, strokeWidth=0.5))

# Bohr model of sodium (2, 8, 1)
def bohr_sodium():
    d = Drawing(230, 230); cx, cy = 115, 115
    for r in (30, 55, 80):
        d.add(Circle(cx, cy, r, fillColor=None, strokeColor=SH, strokeWidth=0.8))
    d.add(Circle(cx, cy, 16, fillColor=NUC, strokeColor=None))
    d.add(String(cx, cy+2, '11p', fontSize=7.5, textAnchor='middle', fillColor=white))
    d.add(String(cx, cy-8, '12n', fontSize=7.5, textAnchor='middle', fillColor=white))
    _electrons(d, cx, cy, 30, 2)
    _electrons(d, cx, cy, 55, 8)
    _electrons(d, cx, cy, 80, 1)
    d.add(String(cx, 8, 'Sodium atom  (2, 8, 1)', fontSize=9, textAnchor='middle', fillColor=black))
    return d

# A/Z standard notation
def az_notation():
    d = Drawing(260, 150)
    d.add(String(150, 80, 'Na', fontSize=42, textAnchor='start', fillColor=black, fontName='Helvetica-Bold'))
    d.add(String(142, 108, '23', fontSize=20, textAnchor='end', fillColor=NUC, fontName='Helvetica-Bold'))
    d.add(String(142, 74, '11', fontSize=20, textAnchor='end', fillColor=EL, fontName='Helvetica-Bold'))
    d.add(String(18, 128, 'A = mass number (protons + neutrons)', fontSize=8, textAnchor='start', fillColor=NUC))
    d.add(String(18, 40, 'Z = atomic number (number of protons)', fontSize=8, textAnchor='start', fillColor=EL))
    d.add(Line(110, 118, 146, 108, strokeColor=NUC, strokeWidth=0.6))
    d.add(Line(110, 50, 146, 72, strokeColor=EL, strokeWidth=0.6))
    d.add(String(130, 18, 'neutrons = A \u2212 Z = 23 \u2212 11 = 12', fontSize=9, textAnchor='middle', fillColor=black))
    return d

# Hydrogen isotopes
def h_isotopes():
    d = Drawing(360, 170)
    def mini(cx, label, n_neutrons):
        d.add(Circle(cx, 100, 40, fillColor=None, strokeColor=SH, strokeWidth=0.8))
        d.add(Circle(cx, 100, 13, fillColor=NUC, strokeColor=None))
        d.add(String(cx, 102, '1p', fontSize=6.5, textAnchor='middle', fillColor=white))
        if n_neutrons:
            d.add(String(cx, 93, '%dn'%n_neutrons, fontSize=6.5, textAnchor='middle', fillColor=white))
        _electrons(d, cx, 100, 40, 1)
        d.add(String(cx, 45, label, fontSize=8.5, textAnchor='middle', fillColor=black))
    mini(60, 'Protium (0n)', 0)
    mini(180, 'Deuterium (1n)', 1)
    mini(300, 'Tritium (2n)', 2)
    d.add(String(180, 20, 'Isotopes of hydrogen \u2014 same protons (1), different neutrons', fontSize=8, textAnchor='middle', fillColor=black))
    return d

# Matter classification flowchart
def matter_chart():
    d = Drawing(380, 220)
    def box(x, y, w, h, text, fill='#eef3f6'):
        d.add(Rect(x, y, w, h, rx=3, ry=3, fillColor=HexColor(fill), strokeColor=SH, strokeWidth=0.9))
        d.add(String(x+w/2, y+h/2-3.5, text, fontSize=10, textAnchor='middle', fillColor=black))
    def link(x1, y1, x2, y2):
        d.add(Line(x1, y1, x2, y2, strokeColor=SH, strokeWidth=0.8))
    box(150, 190, 80, 22, 'MATTER', '#d7e6f2')
    box(55, 145, 95, 22, 'Pure substances')
    box(240, 145, 95, 22, 'Mixtures')
    link(190, 190, 102, 167); link(190, 190, 287, 167)
    box(20, 100, 70, 20, 'Elements'); box(100, 100, 70, 20, 'Compounds')
    link(102, 145, 55, 120); link(102, 145, 135, 120)
    box(205, 100, 70, 20, 'Homogeneous'); box(285, 100, 80, 20, 'Heterogeneous')
    link(287, 145, 240, 120); link(287, 145, 325, 120)
    box(20, 62, 70, 18, 'Fe, O2'); box(100, 62, 70, 18, 'H2O, CO2')
    box(205, 62, 70, 18, 'Salt solution'); box(285, 62, 80, 18, 'Lime + water')
    link(55, 100, 55, 80); link(135, 100, 135, 80); link(240, 100, 240, 80); link(325, 100, 325, 80)
    d.add(String(190, 22, 'Classification of matter by chemical composition', fontSize=10, textAnchor='middle', fillColor=black))
    return d

save(bohr_sodium(), 'a_bohr_na')
save(az_notation(), 'a_az')
save(h_isotopes(), 'a_isotopes')
save(matter_chart(), 'a_matter')
