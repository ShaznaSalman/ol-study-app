# -*- coding: utf-8 -*-
"""Original diagrams for G11 ICT Lesson 6 (ICT and society)."""
import os
from reportlab.graphics.shapes import Drawing, Line, String, Rect, Circle, Polygon
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11ict6') + '/'
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica'; FB = 'Helvetica-Bold'; ST = HexColor('#1f4e79'); GR = HexColor('#555555')

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def posture():
    d = Drawing(345, 200)
    # desk and monitor
    d.add(Rect(150, 92, 150, 6, fillColor=HexColor('#8a5a2b'), strokeColor=None))
    d.add(Line(290, 92, 290, 20, strokeColor=HexColor('#8a5a2b'), strokeWidth=3))
    d.add(Rect(240, 120, 10, 46, fillColor=HexColor('#333333'), strokeColor=None))
    d.add(Rect(244, 98, 4, 22, fillColor=HexColor('#333333'), strokeColor=None))
    d.add(Rect(170, 98, 40, 4, fillColor=GR, strokeColor=None))
    # chair
    d.add(Rect(60, 70, 60, 6, fillColor=HexColor('#2f6fb0'), strokeColor=None))
    d.add(Rect(56, 76, 6, 70, fillColor=HexColor('#2f6fb0'), strokeColor=None))
    d.add(Line(90, 70, 90, 20, strokeColor=HexColor('#2f6fb0'), strokeWidth=3))
    # person (stick figure)
    P = HexColor('#c0352b')
    d.add(Circle(76, 166, 11, fillColor=None, strokeColor=P, strokeWidth=2))
    d.add(Line(72, 154, 70, 80, strokeColor=P, strokeWidth=2.5))       # back
    d.add(Line(70, 80, 125, 80, strokeColor=P, strokeWidth=2.5))       # thigh
    d.add(Line(125, 80, 125, 22, strokeColor=P, strokeWidth=2.5))      # shin
    d.add(Line(125, 22, 140, 22, strokeColor=P, strokeWidth=2.5))      # foot
    d.add(Line(71, 136, 95, 106, strokeColor=P, strokeWidth=2.2))      # upper arm
    d.add(Line(95, 106, 170, 104, strokeColor=P, strokeWidth=2.2))     # forearm
    # eye line
    d.add(Line(88, 166, 240, 160, strokeColor=HexColor('#2e7d32'), strokeWidth=1, strokeDashArray=[3, 2]))
    lab = [(165, 172, 'screen at eye level or a little lower'), (165, 136, 'screen 18–28 inches away'),
           (150, 112, 'elbows at keyboard level'), (8, 6, 'back straight, feet flat on the floor')]
    for x, y, t in lab:
        d.add(String(x, y, t, fontName=F, fontSize=9, fillColor=black))
    return d

def malware():
    d = Drawing(345, 120)
    items = [('Virus', 'needs a host file;\nspreads when run'), ('Worm', 'spreads by itself\nover networks'),
             ('Trojan', 'looks harmless;\ndoes not replicate'), ('Phishing', 'fake e-mail/link\nsteals details')]
    for i, (t, s) in enumerate(items):
        x = 6 + i * 85
        d.add(Rect(x, 20, 78, 80, rx=6, ry=6, fillColor=HexColor('#fdecea'), strokeColor=HexColor('#c0352b'), strokeWidth=1))
        d.add(String(x + 39, 82, t, fontName=FB, fontSize=10.5, textAnchor='middle', fillColor=HexColor('#c0352b')))
        for j, line in enumerate(s.split('\n')):
            d.add(String(x + 39, 58 - j * 13, line, fontName=F, fontSize=8.5, textAnchor='middle'))
    d.add(String(172, 6, 'Protect: antivirus (updated), firewall, backups, careful with links and USBs', fontName=F, fontSize=8.5, textAnchor='middle', fillColor=ST))
    return d

save(posture(), 'ict6_posture'); save(malware(), 'ict6_malware')
