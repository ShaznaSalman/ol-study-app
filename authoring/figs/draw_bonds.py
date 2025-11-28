# -*- coding: utf-8 -*-
"""Original diagrams for Chapter 10 (Chemical Bonds)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs10/"
os.makedirs(OUT, exist_ok=True)
BLUE = HexColor('#2f6fb0'); RED = HexColor('#c0352b'); GREY = HexColor('#555555')
POS = HexColor('#2f6fb0'); NEG = HexColor('#c0352b'); GREEN = HexColor('#1f7a3d')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow(d, x1, y1, x2, y2, col, w=2.2, head=8):
    d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=w)); a = math.atan2(y2-y1, x2-x1)
    for s in (0.42, -0.42):
        d.add(Line(x2, y2, x2-head*math.cos(a-s), y2-head*math.sin(a-s), strokeColor=col, strokeWidth=w))

def shell_atom(d, cx, cy, r_list, electrons, sym, col, dotcol=None):
    """Draw concentric shells with given electron counts and a symbol."""
    dotcol = dotcol or col
    for r in r_list:
        d.add(Circle(cx, cy, r, fillColor=None, strokeColor=HexColor('#aab2bb'), strokeWidth=0.8))
    d.add(Circle(cx, cy, 11, fillColor=col, strokeColor=None))
    d.add(String(cx, cy-4, sym, fontSize=10, textAnchor='middle', fillColor=white))
    for ri, n in zip(r_list, electrons):
        for k in range(n):
            ang = (math.pi/2) + 2*math.pi*k/max(n,1)
            ex, ey = cx+ri*math.cos(ang), cy+ri*math.sin(ang)
            d.add(Circle(ex, ey, 2.2, fillColor=dotcol, strokeColor=None))

# 1. Ionic bond: electron transfer Na -> Cl
def ion_transfer():
    d = Drawing(360, 170)
    shell_atom(d, 70, 90, [20, 34, 46], [2,8,1], 'Na', POS)
    shell_atom(d, 290, 90, [20, 34, 46], [2,8,7], 'Cl', NEG)
    arrow(d, 120, 120, 240, 120, GREEN, w=2.4, head=9)
    d.add(String(180, 128, 'transfers 1 e-', fontSize=8.5, textAnchor='middle', fillColor=GREEN))
    d.add(String(70, 28, 'Na (2,8,1)', fontSize=8.5, textAnchor='middle', fillColor=black))
    d.add(String(290, 28, 'Cl (2,8,7)', fontSize=8.5, textAnchor='middle', fillColor=black))
    d.add(String(180, 150, 'Na+ and Cl- attract \u2192 ionic bond (NaCl)', fontSize=9, textAnchor='middle', fillColor=RED))
    d.add(String(180, 10, 'Metal LOSES an electron; non-metal GAINS it', fontSize=8, textAnchor='middle', fillColor=GREY))
    return d

# 2. Covalent sharing: H2 shares a pair
def covalent_share():
    d = Drawing(340, 150)
    cx1, cx2, cy = 120, 220, 80
    d.add(Circle(cx1, cy, 34, fillColor=None, strokeColor=HexColor('#aab2bb'), strokeWidth=0.9))
    d.add(Circle(cx2, cy, 34, fillColor=None, strokeColor=HexColor('#aab2bb'), strokeWidth=0.9))
    d.add(Circle(cx1, cy, 11, fillColor=BLUE, strokeColor=None)); d.add(String(cx1, cy-4, 'H', fontSize=10, textAnchor='middle', fillColor=white))
    d.add(Circle(cx2, cy, 11, fillColor=RED, strokeColor=None));  d.add(String(cx2, cy-4, 'H', fontSize=10, textAnchor='middle', fillColor=white))
    # shared pair in the overlap region
    d.add(Circle(165, cy+4, 2.6, fillColor=BLUE, strokeColor=None))   # dot
    d.add(String(175, cy+1, '\u00d7', fontSize=9, textAnchor='middle', fillColor=RED))  # cross
    d.add(String(170, cy-26, 'shared pair', fontSize=8, textAnchor='middle', fillColor=GREEN))
    d.add(String(170, 20, 'Covalent bond: two atoms SHARE a pair of electrons (H2)', fontSize=8.6, textAnchor='middle', fillColor=black))
    return d

# 3. Single / double / triple bonds
def bond_types():
    d = Drawing(340, 120)
    def pair(x, label, n):
        d.add(Circle(x-22, 70, 9, fillColor=BLUE, strokeColor=None))
        d.add(Circle(x+22, 70, 9, fillColor=BLUE, strokeColor=None))
        for i in range(n):
            off = (i - (n-1)/2.0)*5
            d.add(Line(x-13, 70+off, x+13, 70+off, strokeColor=GREY, strokeWidth=2))
        d.add(String(x, 44, label, fontSize=8, textAnchor='middle', fillColor=black))
    pair(60, 'single (H2)', 1)
    pair(170, 'double (O2)', 2)
    pair(285, 'triple (N2)', 3)
    d.add(String(170, 20, '1 shared pair = single, 2 = double, 3 = triple', fontSize=8.4, textAnchor='middle', fillColor=GREEN))
    return d

# 4. Polar water molecule (angular) with partial charges
def water_polar():
    d = Drawing(300, 150)
    ox, oy = 150, 95
    d.add(Circle(ox, oy, 18, fillColor=RED, strokeColor=None)); d.add(String(ox, oy-5, 'O', fontSize=12, textAnchor='middle', fillColor=white))
    h1 = (ox-55, oy-45); h2 = (ox+55, oy-45)
    for hx, hy in (h1, h2):
        d.add(Line(ox, oy, hx, hy, strokeColor=GREY, strokeWidth=3))
        d.add(Circle(hx, hy, 12, fillColor=BLUE, strokeColor=None)); d.add(String(hx, hy-4, 'H', fontSize=10, textAnchor='middle', fillColor=white))
        d.add(String(hx, hy+18, '\u03b4+', fontSize=10, textAnchor='middle', fillColor=BLUE))
    d.add(String(ox+26, oy+6, '\u03b4\u2013', fontSize=11, textAnchor='middle', fillColor=RED))
    d.add(String(ox, 20, 'Water: angular shape, polar covalent (O is \u03b4\u2013, H is \u03b4+)', fontSize=8.4, textAnchor='middle', fillColor=black))
    return d

save(ion_transfer(), 'ion_transfer')
save(covalent_share(), 'covalent_share')
save(bond_types(), 'bond_types')
save(water_polar(), 'water_polar')
