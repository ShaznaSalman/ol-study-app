# -*- coding: utf-8 -*-
"""Original diagrams for Chapter 16 (Changes in Matter)."""
import os
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Polygon, Circle
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs16/"
os.makedirs(OUT, exist_ok=True)
RED=HexColor('#c0352b'); BLUE=HexColor('#2f6fb0'); GREEN=HexColor('#1f7a3d'); GREY=HexColor('#555555'); ORANGE=HexColor('#b5651d'); PUR=HexColor('#7a3b8f')

def save(d, name):
    tmp = OUT+name+'.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT+name+'.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

# 1. Activity series ladder (most reactive at top)
def activity_series():
    metals = [('K','Potassium'),('Na','Sodium'),('Ca','Calcium'),('Mg','Magnesium'),
              ('Al','Aluminium'),('Zn','Zinc'),('Fe','Iron'),('Sn','Tin'),('Pb','Lead'),
              ('(H)','Hydrogen'),('Cu','Copper'),('Hg','Mercury'),('Ag','Silver'),('Pt','Platinum'),('Au','Gold')]
    d = Drawing(300, 320)
    n=len(metals); h=17; gap=2; y0=320-h-4
    for i,(sym,name) in enumerate(metals):
        y=y0-i*(h+gap)
        # colour gradient red(top reactive)->green(bottom)
        frac=i/(n-1.0)
        col=HexColor('#%02x%02x%02x' % (int(192-120*frac), int(53+120*frac), int(43+10*frac)))
        d.add(Rect(60, y, 60, h, fillColor=col, strokeColor=white, strokeWidth=0.5))
        d.add(String(90, y+5, sym, fontSize=8.6, textAnchor='middle', fillColor=white))
        d.add(String(128, y+5, name, fontSize=7.4, fillColor=black))
    # arrow for reactivity
    d.add(Line(40, y0+h, 40, y0-(n-1)*(h+gap), strokeColor=GREY, strokeWidth=1.4))
    d.add(Polygon([40, y0-(n-1)*(h+gap)-6, 36, y0-(n-1)*(h+gap)+2, 44, y0-(n-1)*(h+gap)+2], fillColor=GREY))
    d.add(String(20, (y0+ y0-(n-1)*(h+gap))/2, 'reactivity', fontSize=7.4, fillColor=black))
    d.add(String(90, y0+h+2, 'MOST reactive', fontSize=7, textAnchor='middle', fillColor=RED))
    d.add(String(90, y0-(n-1)*(h+gap)-12, 'LEAST reactive', fontSize=7, textAnchor='middle', fillColor=GREEN))
    return d

# 2. Four reaction types
def reaction_types():
    d = Drawing(330, 210)
    def row(y, title, eqn, col):
        d.add(Rect(10, y, 150, 22, rx=3, ry=3, fillColor=col, strokeColor=None))
        d.add(String(85, y+7, title, fontSize=8.2, textAnchor='middle', fillColor=white))
        d.add(String(175, y+7, eqn, fontSize=8.6, fillColor=black))
    row(176, 'Combination', 'A + B \u2192 C', GREEN)
    row(136, 'Decomposition', 'A \u2192 B + C', BLUE)
    row(96, 'Single displacement', 'A + BC \u2192 AC + B', ORANGE)
    row(56, 'Double displacement', 'AB + CD \u2192 AD + CB', PUR)
    d.add(String(165, 30, 'e.g. 2Mg + O2 \u2192 2MgO   |   Zn + CuSO4 \u2192 ZnSO4 + Cu', fontSize=7, textAnchor='middle', fillColor=black))
    d.add(String(165, 16, 'The four types of chemical reaction', fontSize=8.4, textAnchor='middle', fillColor=black))
    return d

# 3. Three gas tests
def gas_tests():
    d = Drawing(330, 160)
    def tube(cx, label, col):
        d.add(Rect(cx-11, 40, 22, 70, rx=11, ry=11, fillColor=HexColor('#eef3f7'), strokeColor=GREY, strokeWidth=1))
        d.add(String(cx, 120, label, fontSize=8, textAnchor='middle', fillColor=col))
    # hydrogen: pop (flame)
    tube(55, 'Hydrogen', RED)
    d.add(Polygon([52,96,58,96,55,112], fillColor=HexColor('#f08a24'), strokeColor=None))
    d.add(String(55, 28, "burns with a 'pop'", fontSize=6.8, textAnchor='middle', fillColor=black))
    # oxygen: relight glowing splint
    tube(165, 'Oxygen', BLUE)
    d.add(Line(165, 70, 165, 100, strokeColor=HexColor('#8a5a2b'), strokeWidth=2))
    d.add(Circle(165, 101, 3, fillColor=HexColor('#f08a24'), strokeColor=None))
    d.add(String(165, 28, 'relights glowing splint', fontSize=6.8, textAnchor='middle', fillColor=black))
    # CO2: lime water milky
    tube(275, 'Carbon dioxide', GREEN)
    d.add(Rect(264, 41, 22, 22, fillColor=HexColor('#e6e6e6'), strokeColor=None))  # milky
    d.add(String(275, 28, 'turns lime water milky', fontSize=6.8, textAnchor='middle', fillColor=black))
    d.add(String(165, 148, 'Tests for the three gases', fontSize=8.4, textAnchor='middle', fillColor=black))
    return d

save(activity_series(), 'ch_activity')
save(reaction_types(), 'ch_reactions')
save(gas_tests(), 'ch_gastests')
