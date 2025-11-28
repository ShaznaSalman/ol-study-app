# -*- coding: utf-8 -*-
"""Draw clean motion graphs (displacement-time, velocity-time) and save as PNG."""
import os
from reportlab.graphics.shapes import Drawing, Line, Polygon, String, Rect
from reportlab.lib.colors import HexColor, black, white
from reportlab.graphics import renderPDF
import pymupdf, tempfile

OUT = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs2/"
os.makedirs(OUT, exist_ok=True)
AX = HexColor('#333333'); LINE = HexColor('#1f6fd6'); SH = HexColor('#bcd6f2')

def _axes(d, ox, oy, w, h, xlabel, ylabel, title):
    d.add(Line(ox, oy, ox+w, oy, strokeColor=AX, strokeWidth=1.3))       # x-axis
    d.add(Line(ox, oy, ox, oy+h, strokeColor=AX, strokeWidth=1.3))       # y-axis
    d.add(Polygon([ox+w, oy, ox+w-5, oy+3, ox+w-5, oy-3], fillColor=AX))
    d.add(Polygon([ox, oy+h, ox-3, oy+h-5, ox+3, oy+h-5], fillColor=AX))
    d.add(String(ox+w-2, oy-12, xlabel, fontSize=7.5, textAnchor='end', fillColor=black))
    d.add(String(ox-6, oy+h-6, ylabel, fontSize=7.5, textAnchor='end', fillColor=black))
    d.add(String(ox+w/2, oy+h+6, title, fontSize=8.5, textAnchor='middle', fillColor=black))

def save(d, name):
    tmp = OUT+name+'.pdf'
    renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp)
    doc[0].get_pixmap(dpi=200).save(OUT+name+'.png')
    doc.close(); os.remove(tmp)
    print('wrote', name)

# 1. displacement-time straight line (uniform velocity), passes (1,3)..(5,15)
def dt_uniform():
    d = Drawing(240, 170); ox, oy, w, h = 34, 28, 180, 120
    _axes(d, ox, oy, w, h, 'time t (s)', 's (m)', 'Displacement\u2013time')
    sx, sy = 30, 7.0   # 6 s -> 180px ; 18 m -> 120px approx
    d.add(Line(ox, oy, ox+6*sx, oy+18*sy, strokeColor=LINE, strokeWidth=2))
    for (t, s) in [(1,3),(3,9),(5,15)]:
        d.add(String(ox+t*sx, oy+s*sy+3, '(%d,%d)'%(t,s), fontSize=6, textAnchor='middle', fillColor=black))
    return d

# 2. velocity-time sloping line (uniform acceleration), 0->18 in 6 s
def vt_accel():
    d = Drawing(240, 170); ox, oy, w, h = 34, 28, 180, 120
    _axes(d, ox, oy, w, h, 'time t (s)', 'v (m/s)', 'Velocity\u2013time (A)')
    sx, sy = 28, 6.3
    d.add(Line(ox, oy, ox+6*sx, oy+18*sy, strokeColor=LINE, strokeWidth=2))
    d.add(String(ox+6*sx, oy+18*sy+4, '(6,18)', fontSize=6.5, textAnchor='middle', fillColor=black))
    return d

# 3. velocity-time horizontal (constant velocity 6 for 8 s), area shaded
def vt_const():
    d = Drawing(240, 170); ox, oy, w, h = 34, 28, 180, 120
    _axes(d, ox, oy, w, h, 'time t (s)', 'v (m s\u207b\u00b9)', 'Velocity\u2013time (B)')
    sx, sy = 20, 11
    vy = oy+6*sy; xend = ox+8*sx
    d.add(Rect(ox, oy, 8*sx, 6*sy, fillColor=SH, strokeColor=None))
    d.add(Line(ox, vy, xend, vy, strokeColor=LINE, strokeWidth=2))
    d.add(Line(xend, oy, xend, vy, strokeColor=LINE, strokeWidth=1, strokeDashArray=[2,2]))
    d.add(String(ox+4*sx, oy+3*sy, 'area', fontSize=7, textAnchor='middle', fillColor=black))
    d.add(String(ox-6, vy, '6', fontSize=7, textAnchor='end', fillColor=black))
    d.add(String(xend, oy-10, '8', fontSize=7, textAnchor='middle', fillColor=black))
    return d

# 4. velocity-time triangle (0->12 in 4 s), area shaded
def vt_triangle():
    d = Drawing(240, 170); ox, oy, w, h = 34, 28, 180, 120
    _axes(d, ox, oy, w, h, 'time t (s)', 'v (m s\u207b\u00b9)', 'Velocity\u2013time (C)')
    sx, sy = 34, 8.5
    xend = ox+4*sx; vy = oy+12*sy
    d.add(Polygon([ox, oy, xend, oy, xend, vy], fillColor=SH, strokeColor=None))
    d.add(Line(ox, oy, xend, vy, strokeColor=LINE, strokeWidth=2))
    d.add(Line(xend, oy, xend, vy, strokeColor=LINE, strokeWidth=1, strokeDashArray=[2,2]))
    d.add(String(ox+2.3*sx, oy+3.5*sy, 'area', fontSize=7, textAnchor='middle', fillColor=black))
    d.add(String(xend, vy+4, '(4,12)', fontSize=6.5, textAnchor='middle', fillColor=black))
    return d

save(dt_uniform(), 'g_dt_uniform')
save(vt_accel(), 'g_vt_accel')
save(vt_const(), 'g_vt_const')
save(vt_triangle(), 'g_vt_triangle')
