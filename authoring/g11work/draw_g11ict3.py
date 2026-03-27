# -*- coding: utf-8 -*-
"""Original diagrams for G11 ICT Lesson 3 (Internet and e-mail)."""
import os, math
from reportlab.graphics.shapes import Drawing, Line, String, Rect, Polygon
from reportlab.lib.colors import HexColor, black
from reportlab.graphics import renderPDF
from reportlab.pdfbase.pdfmetrics import stringWidth
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11ict3') + '/'
os.makedirs(OUT, exist_ok=True)
F = 'Helvetica'; FB = 'Helvetica-Bold'; FILL = HexColor('#e3eef9'); ST = HexColor('#1f4e79')
COLS = [HexColor('#c0352b'), HexColor('#2e7d32'), HexColor('#2f6fb0'), HexColor('#7b3fa0'), HexColor('#b26a00')]

def save(d, name):
    tmp = OUT + name + '.pdf'; renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); doc[0].get_pixmap(dpi=200).save(OUT + name + '.png'); doc.close(); os.remove(tmp)
    print('wrote', name)

def arrow(d, x1, y1, x2, y2, col=ST):
    d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=1.2)); a = math.atan2(y2 - y1, x2 - x1)
    d.add(Polygon([x2, y2, x2 - 7 * math.cos(a - 0.4), y2 - 7 * math.sin(a - 0.4), x2 - 7 * math.cos(a + 0.4), y2 - 7 * math.sin(a + 0.4)], fillColor=col, strokeColor=None))

def url():
    d = Drawing(345, 110)
    parts = [('http://', 'protocol'), ('www.', 'web service'), ('edupub.gov.lk', 'domain name'), ('/e-books/english/', 'folder path'), ('ict.pdf', 'file name')]
    size = 11; total = sum(stringWidth(p, FB, size) for p, _ in parts); x = (345 - total) / 2
    for i, (p, lab) in enumerate(parts):
        w = stringWidth(p, FB, size)
        d.add(String(x, 62, p, fontName=FB, fontSize=size, fillColor=COLS[i]))
        cx = x + w / 2
        ly = 30 if i % 2 == 0 else 88
        d.add(Line(cx, 58 if ly < 60 else 74, cx, ly + (10 if ly < 60 else -3), strokeColor=COLS[i], strokeWidth=0.8))
        d.add(String(cx, ly, lab, fontName=F, fontSize=9, textAnchor='middle', fillColor=COLS[i]))
        x += w
    d.add(String(172, 8, 'gov = government, lk = Sri Lanka (top level domain)', fontName=F, fontSize=9, textAnchor='middle'))
    return d

def dns():
    d = Drawing(345, 130)
    def box(x, y, w, t1, t2=None):
        d.add(Rect(x, y, w, 34, rx=5, ry=5, fillColor=FILL, strokeColor=ST, strokeWidth=1))
        d.add(String(x + w / 2, y + (19 if t2 else 13), t1, fontName=FB, fontSize=9, textAnchor='middle'))
        if t2: d.add(String(x + w / 2, y + 7, t2, fontName=F, fontSize=8.5, textAnchor='middle'))
    box(5, 80, 90, 'Client', 'browser')
    box(240, 80, 100, 'DNS server', 'name to IP')
    box(240, 10, 100, 'Web server', '209.191.122.70')
    arrow(d, 95, 103, 240, 103); d.add(String(167, 108, '1  www.yahoo.com ?', fontName=F, fontSize=8.5, textAnchor='middle'))
    arrow(d, 240, 88, 95, 88); d.add(String(167, 76, '2  IP address', fontName=F, fontSize=8.5, textAnchor='middle'))
    arrow(d, 60, 80, 240, 30); d.add(String(115, 42, '3  request page', fontName=F, fontSize=8.5, textAnchor='middle'))
    arrow(d, 240, 20, 40, 78, HexColor('#2e7d32')); d.add(String(125, 10, '4  web page sent', fontName=F, fontSize=8.5, textAnchor='middle', fillColor=HexColor('#2e7d32')))
    return d

save(url(), 'ict3_url'); save(dns(), 'ict3_dns')
