# -*- coding: utf-8 -*-
"""Simple vector apparatus/setup diagrams for the Activities document.
All drawings are <= 150 pt wide so they fit the setup column without clipping,
and labels are kept clear of the flame/apparatus."""
from reportlab.graphics.shapes import Drawing, Rect, Circle, Ellipse, Line, Polygon, String
from reportlab.lib.colors import HexColor, white, black

GREY = HexColor('#555555')
LGREY = HexColor('#888888')

def _label(d, cx, y, text, size=6.6):
    d.add(String(cx, y, text, fontSize=size, textAnchor='middle', fillColor=black))

def _tube(d, cx, by, w, h, liquid, frac=0.5):
    half = w/2.0
    d.add(Rect(cx-half, by, w, h, rx=half, ry=half, fillColor=white, strokeColor=GREY, strokeWidth=1.2))
    if frac > 0:
        lh = max(h*frac, w)
        d.add(Rect(cx-half, by, w, lh, rx=half, ry=half, fillColor=HexColor(liquid), strokeColor=None))
    d.add(Rect(cx-half, by, w, h, rx=half, ry=half, fillColor=None, strokeColor=GREY, strokeWidth=1.2))

def _flame(d, cx, by):
    """Burner + flame; base sits at (by-18)."""
    d.add(Rect(cx-2.5, by-16, 5, 16, fillColor=HexColor('#777777'), strokeColor=None))
    d.add(Rect(cx-9, by-18, 18, 3, fillColor=HexColor('#777777'), strokeColor=None))
    d.add(Polygon([cx-8, by, cx+8, by, cx+4, by+13, cx, by+20, cx-4, by+13], fillColor=HexColor('#f08a24'), strokeColor=None))
    d.add(Polygon([cx-3.5, by+2, cx+3.5, by+2, cx, by+12], fillColor=HexColor('#ffd33d'), strokeColor=None))

def _tripod(d, cx, bar_y, half=26):
    d.add(Line(cx-half+5, bar_y, cx-half-2, bar_y-24, strokeColor=GREY, strokeWidth=1.2))
    d.add(Line(cx+half-5, bar_y, cx+half+2, bar_y-24, strokeColor=GREY, strokeWidth=1.2))
    d.add(Line(cx-half, bar_y, cx+half, bar_y, strokeColor=GREY, strokeWidth=1.2))

def _crucible(d, cx, bottom_y, top_w=30, bot_w=20, h=20):
    d.add(Polygon([cx-bot_w/2, bottom_y, cx+bot_w/2, bottom_y,
                   cx+top_w/2, bottom_y+h, cx-top_w/2, bottom_y+h],
                  fillColor=HexColor('#9a9a9a'), strokeColor=GREY))

def _dropper(d, cx, ty, color='#c8832a'):
    d.add(Ellipse(cx, ty+20, 5, 8, fillColor=HexColor('#d9e6ef'), strokeColor=GREY, strokeWidth=0.8))
    d.add(Rect(cx-1.6, ty, 3.2, 14, fillColor=HexColor('#d9e6ef'), strokeColor=GREY, strokeWidth=0.6))
    d.add(Circle(cx, ty-4, 2.2, fillColor=HexColor(color), strokeColor=None))

# ---------------- setups ----------------
def simple_tube(color, dropcol='#b98a3a'):
    d = Drawing(150, 128)
    _dropper(d, 75, 86, dropcol)
    _tube(d, 75, 20, 20, 56, color, 0.55)
    _label(d, 75, 8, 'test tube')
    return d

def globules_tube(color='#c0352b'):
    d = Drawing(150, 128)
    _dropper(d, 75, 86, '#b23b2b')
    _tube(d, 75, 20, 20, 56, '#f3e6bf', 0.55)
    for gx, gy, r in [(71,29,3.2),(80,35,2.7),(73,41,3.0),(79,47,2.4),(75,24,2.2),(70,47,2.0),(78,29,2.3)]:
        d.add(Circle(gx, gy, r, fillColor=HexColor('#c0352b'), strokeColor=None))
    _label(d, 75, 8, 'red globules in oil')
    return d

def waterbath(color):
    d = Drawing(150, 140)
    _flame(d, 75, 32)
    d.add(Rect(45, 54, 60, 44, fillColor=None, strokeColor=GREY, strokeWidth=1.2))
    d.add(Rect(47, 56, 56, 24, fillColor=HexColor('#bfe0f2'), strokeColor=None))
    _tube(d, 75, 62, 16, 54, color, 0.5)
    _label(d, 75, 10, 'water bath + heat')
    return d

def crucible_glass(color='#bfe0f2'):
    d = Drawing(150, 150)
    _flame(d, 75, 44)
    _tripod(d, 75, 80, 26)
    _crucible(d, 75, 81, 30, 20, 20)
    d.add(Polygon([50, 120, 100, 126, 100, 130, 50, 124], fillColor=HexColor('#d9ecf7'), strokeColor=GREY, strokeWidth=0.8))
    for x in (64, 76, 88):
        d.add(Circle(x, 119, 2.0, fillColor=HexColor('#7fb8dd'), strokeColor=None))
    _label(d, 75, 137, 'glass sheet')
    _label(d, 75, 8, 'crucible + heat')
    return d

def crucible_paper(color='#222222'):
    d = Drawing(150, 140)
    _flame(d, 40, 44)
    _tripod(d, 40, 80, 22)
    _crucible(d, 40, 81, 26, 18, 20)
    _label(d, 40, 8, 'heat the sample')
    d.add(Rect(92, 52, 50, 58, fillColor=white, strokeColor=GREY, strokeWidth=1))
    for y in (64, 76, 88, 100):
        d.add(Line(100, y, 134, y, strokeColor=HexColor('#222222'), strokeWidth=1.6))
    _label(d, 117, 44, 'black marks')
    return d

def tile_test(color):
    d = Drawing(150, 128)
    _tube(d, 26, 24, 20, 60, color, 0.55)
    _label(d, 26, 10, 'test tube')
    d.add(Rect(64, 36, 80, 44, rx=4, ry=4, fillColor=white, strokeColor=GREY, strokeWidth=1))
    cols = ['#241f4a', '#3a3f86', '#6f74b0', '#b9a24a', '#c79a3a']
    for i, c in enumerate(cols):
        d.add(Circle(78+i*14, 58, 5.2, fillColor=HexColor(c), strokeColor=LGREY, strokeWidth=0.5))
    _label(d, 104, 24, 'drops on white tile')
    return d

def two_tubes(color):
    d = Drawing(150, 128)
    _dropper(d, 60, 92, '#2f7fd0')
    _tube(d, 46, 20, 18, 58, color, 0.5)
    _tube(d, 86, 20, 18, 58, color, 0.5)
    _label(d, 66, 8, 'two test tubes')
    return d

# ---------------- physics setups ----------------
import math as _math
BOXC = HexColor('#cfe0f2'); EDG = HexColor('#2f4b8f'); RED = HexColor('#c0352b')

def _arrow(d, x1, y1, x2, y2, col, w=2.0, head=6):
    d.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=w)); a = _math.atan2(y2-y1, x2-x1)
    for s in (0.45, -0.45):
        d.add(Line(x2, y2, x2-head*_math.cos(a-s), y2-head*_math.sin(a-s), strokeColor=col, strokeWidth=w))

def _table(d, x1, x2, y):
    d.add(Line(x1, y, x2, y, strokeColor=HexColor('#8a6d3b'), strokeWidth=1.6))
    k = x1+6
    while k < x2:
        d.add(Line(k, y, k-5, y-6, strokeColor=HexColor('#8a6d3b'), strokeWidth=0.8)); k += 14

def _spring_balance(d, x, y, w=30):
    # body
    d.add(Rect(x, y-7, w, 14, rx=3, ry=3, fillColor=white, strokeColor=GREY, strokeWidth=1))
    d.add(String(x+w/2, y-3, 'N', fontSize=7, textAnchor='middle', fillColor=GREY))

def _spring(d, x1, x2, y):
    n = 6; dx = (x2-x1)/float(n)
    pts = [x1, y]
    for i in range(n):
        pts += [x1+dx*(i+0.5), y+(5 if i % 2 == 0 else -5)]
    pts += [x2, y]
    d.add(Polygon(pts, fillColor=None, strokeColor=GREY, strokeWidth=1))

def newton_block(color=None, label='block', stacks=1, sand=False):
    d = Drawing(165, 110)
    _table(d, 8, 158, 40)
    for s in range(stacks):
        d.add(Rect(30, 41+s*18, 44, 17, fillColor=BOXC, strokeColor=EDG, strokeWidth=1))
    if sand:
        d.add(Line(30, 41, 74, 41, strokeColor=RED, strokeWidth=2))
        _label(d, 52, 82, 'rough sandpaper', 6.2)
    _label(d, 52, 30, label, 6.5)
    cy = 50
    _spring(d, 74, 104, cy)
    _spring_balance(d, 104, cy)
    _arrow(d, 134, cy, 158, cy, EDG)
    _label(d, 150, cy+8, 'pull', 6.2)
    _label(d, 119, 30, 'Newton balance', 6.2)
    return d

def sandpaper_block(color=None):
    return newton_block(sand=True, label='block')

def stacked_blocks(color=None):
    return newton_block(stacks=3, label='weights stacked')

def trolley_band(color=None):
    d = Drawing(165, 110)
    _table(d, 8, 158, 30)
    d.add(Rect(35, 32, 55, 24, fillColor=BOXC, strokeColor=EDG, strokeWidth=1))
    d.add(Circle(48, 30, 6, fillColor=white, strokeColor=GREY, strokeWidth=1))
    d.add(Circle(77, 30, 6, fillColor=white, strokeColor=GREY, strokeWidth=1))
    _label(d, 62, 44, 'trolley', 6.5)
    # rubber band (wavy) pulled to the right
    _spring(d, 90, 128, 46)
    _arrow(d, 128, 46, 152, 46, RED)
    _label(d, 120, 60, 'rubber band (pull)', 6.2)
    return d

def balloon(color=None):
    d = Drawing(150, 110)
    d.add(Ellipse(80, 70, 34, 24, fillColor=HexColor('#f3a0a0'), strokeColor=GREY, strokeWidth=1))
    d.add(Polygon([48, 70, 34, 64, 34, 76], fillColor=HexColor('#f3a0a0'), strokeColor=GREY))  # neck
    _arrow(d, 34, 70, 6, 70, RED)       # air out (action)
    _label(d, 20, 80, 'air out', 6.2)
    _arrow(d, 110, 70, 140, 70, EDG)    # balloon moves (reaction)
    _label(d, 128, 80, 'balloon moves', 6.0)
    _label(d, 75, 30, 'action ↔ reaction', 6.5)
    return d

def auxanometer(color=None):
    d = Drawing(165, 130)
    # stand
    d.add(Rect(18, 12, 8, 100, fillColor=HexColor('#9aa0a6'), strokeColor=GREY, strokeWidth=0.8))
    d.add(Rect(10, 8, 40, 6, fillColor=HexColor('#9aa0a6'), strokeColor=GREY))
    # pulley
    d.add(Circle(120, 100, 9, fillColor=white, strokeColor=GREY, strokeWidth=1))
    d.add(Circle(120, 100, 2, fillColor=GREY, strokeColor=None))
    # pot + plant
    d.add(Polygon([60, 14, 92, 14, 88, 34, 64, 34], fillColor=HexColor('#c08457'), strokeColor=GREY))
    d.add(Line(76, 34, 76, 92, strokeColor=HexColor('#4a7a2a'), strokeWidth=2))   # stem
    d.add(Ellipse(70, 70, 8, 4, fillColor=HexColor('#6aa84f'), strokeColor=None))
    d.add(Ellipse(82, 82, 8, 4, fillColor=HexColor('#6aa84f'), strokeColor=None))
    # thread shoot -> pulley -> weight
    d.add(Line(76, 92, 120, 100, strokeColor=GREY, strokeWidth=0.8))
    d.add(Line(129, 100, 129, 55, strokeColor=GREY, strokeWidth=0.8))
    d.add(Rect(124, 42, 10, 13, fillColor=HexColor('#777777'), strokeColor=GREY))  # weight
    # scale + indicator
    d.add(Rect(26, 60, 5, 45, fillColor=white, strokeColor=GREY, strokeWidth=0.6))
    for yy in range(62, 104, 6):
        d.add(Line(26, yy, 31, yy, strokeColor=GREY, strokeWidth=0.4))
    d.add(Polygon([31, 88, 40, 85, 40, 91], fillColor=RED, strokeColor=None))      # indicator
    _label(d, 125, 118, 'pulley', 6)
    _label(d, 82, 6, 'pot + plant', 6.2)
    _label(d, 28, 52, 'scale', 6)
    return d

def microscope(color=None):
    d = Drawing(140, 120)
    # base
    d.add(Polygon([30, 12, 110, 12, 100, 24, 40, 24], fillColor=HexColor('#9aa0a6'), strokeColor=GREY))
    # stage
    d.add(Rect(44, 54, 54, 8, fillColor=HexColor('#c9ccd1'), strokeColor=GREY, strokeWidth=0.8))
    d.add(Rect(60, 50, 22, 4, fillColor=HexColor('#d9e6ef'), strokeColor=GREY, strokeWidth=0.6))  # slide
    # arm (curved-ish) + body tube
    d.add(Rect(96, 24, 10, 70, fillColor=HexColor('#9aa0a6'), strokeColor=GREY, strokeWidth=0.8))
    d.add(Rect(66, 66, 12, 34, fillColor=HexColor('#7f868d'), strokeColor=GREY, strokeWidth=0.8))  # body tube
    d.add(Circle(72, 104, 7, fillColor=HexColor('#c9ccd1'), strokeColor=GREY, strokeWidth=0.8))     # eyepiece
    d.add(Rect(68, 60, 8, 7, fillColor=HexColor('#555555'), strokeColor=None))                      # objective
    _label(d, 70, 30, 'slide on the stage', 6.2)
    _label(d, 70, 6, 'light microscope', 6.4)
    return d

def observe(color=None):
    d = Drawing(140, 110)
    # a watch glass / dish with a shiny piece + knife
    d.add(Ellipse(70, 45, 40, 10, fillColor=HexColor('#e8eef3'), strokeColor=GREY, strokeWidth=1))
    d.add(Rect(58, 44, 24, 12, fillColor=HexColor('#c9ccd1'), strokeColor=GREY, strokeWidth=1))
    _label(d, 70, 30, 'freshly cut metal', 6.2)
    d.add(Line(95, 70, 120, 58, strokeColor=GREY, strokeWidth=3))  # knife blade
    d.add(Rect(118, 54, 14, 6, fillColor=HexColor('#8a5a2b'), strokeColor=None))  # handle
    _label(d, 108, 80, 'knife', 6.2)
    return d

def conductivity(color='#bfe0f2'):
    """Beaker of solution with two carbon electrodes, a bulb and a battery."""
    d = Drawing(150, 125)
    # beaker with solution
    d.add(Rect(14, 10, 60, 46, fillColor=HexColor(color), strokeColor=GREY, strokeWidth=1.2))
    d.add(Line(14, 56, 14, 10, strokeColor=GREY, strokeWidth=1.2))
    d.add(Line(74, 56, 74, 10, strokeColor=GREY, strokeWidth=1.2))
    d.add(Line(14, 10, 74, 10, strokeColor=GREY, strokeWidth=1.2))
    _label(d, 44, 2, 'solution', 6.2)
    # two carbon rods
    d.add(Rect(30, 30, 4, 48, fillColor=HexColor('#333333'), strokeColor=None))
    d.add(Rect(54, 30, 4, 48, fillColor=HexColor('#333333'), strokeColor=None))
    _label(d, 32, 82, 'carbon', 5.8); _label(d, 56, 82, 'rods', 5.8)
    # wires up to bulb and battery
    d.add(Line(32, 78, 32, 100, strokeColor=GREY, strokeWidth=1))
    d.add(Line(32, 100, 95, 100, strokeColor=GREY, strokeWidth=1))
    d.add(Line(56, 78, 56, 90, strokeColor=GREY, strokeWidth=1))
    d.add(Line(56, 90, 120, 90, strokeColor=GREY, strokeWidth=1))
    # bulb
    d.add(Circle(95, 108, 9, fillColor=HexColor('#ffe9a8'), strokeColor=GREY, strokeWidth=1))
    d.add(Line(90, 104, 100, 112, strokeColor=HexColor('#b5651d'), strokeWidth=0.8))
    d.add(Line(100, 104, 90, 112, strokeColor=HexColor('#b5651d'), strokeWidth=0.8))
    _label(d, 95, 120, 'bulb', 6.0)
    d.add(Line(95, 100, 95, 99, strokeColor=GREY, strokeWidth=1))
    d.add(Line(104, 108, 120, 108, strokeColor=GREY, strokeWidth=1))
    d.add(Line(120, 108, 120, 90, strokeColor=GREY, strokeWidth=1))
    # battery
    d.add(Rect(112, 78, 20, 10, fillColor=HexColor('#cfd6dd'), strokeColor=GREY, strokeWidth=1))
    _label(d, 122, 70, 'battery', 6.0)
    d.add(Line(112, 90, 120, 90, strokeColor=GREY, strokeWidth=1))
    return d

def lattice(color='#cfe0f2'):
    """Sodium-chloride style ionic lattice: alternating + and - ions."""
    d = Drawing(140, 120)
    import math as _m
    pos = HexColor('#2f6fb0'); neg = HexColor('#c0352b')
    base = [(30,30),(70,30),(110,30),(50,62),(90,62),(30,94),(70,94),(110,94)]
    # draw connecting lines first
    pts = [(25,30),(65,30),(105,30),(45,62),(85,62),(25,94),(65,94),(105,94)]
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            dx=pts[i][0]-pts[j][0]; dy=pts[i][1]-pts[j][1]
            if _m.hypot(dx,dy) < 46:
                d.add(Line(pts[i][0],pts[i][1],pts[j][0],pts[j][1],strokeColor=LGREY,strokeWidth=0.7))
    for k,(x,y) in enumerate(pts):
        c = pos if (k%2==0) else neg
        d.add(Circle(x,y,8,fillColor=c,strokeColor=GREY,strokeWidth=0.8))
        d.add(String(x,y-3,'+' if k%2==0 else '–',fontSize=9,textAnchor='middle',fillColor=white))
    _label(d,70,6,'+ = Na+      – = Cl−',6.4)
    return d

def door_moment(color=None):
    """A door hinged on the left; force applied far from hinge (near handle)."""
    d = Drawing(150, 120)
    # hinge post
    d.add(Rect(10, 15, 6, 90, fillColor=HexColor('#8a6d3b'), strokeColor=None))
    _label(d, 13, 108, 'hinge', 6.0)
    # door
    d.add(Rect(16, 25, 104, 70, fillColor=HexColor('#cfe0f2'), strokeColor=EDG, strokeWidth=1.2))
    _label(d, 60, 58, 'door', 6.6)
    # handle
    d.add(Circle(110, 60, 3, fillColor=GREY, strokeColor=None))
    # Newton balance + force arrow near the far edge
    _arrow(d, 120, 60, 148, 60, RED, w=2.4, head=8)
    _label(d, 135, 68, 'force', 6.0)
    # small arrow near hinge (large force needed)
    _arrow(d, 30, 100, 44, 100, HexColor('#888888'), w=1.4, head=5)
    _label(d, 60, 100, 'small d → big force', 5.6)
    return d

def pivot_stick(color=None):
    """Horizontal stick pivoted at O (left), holes marked, balance pulling at far end."""
    d = Drawing(165, 100)
    _table(d, 8, 158, 20)
    # stick
    d.add(Rect(18, 52, 120, 10, fillColor=HexColor('#d8b98a'), strokeColor=GREY, strokeWidth=1))
    # pivot screw at O
    d.add(Circle(26, 57, 4, fillColor=HexColor('#555555'), strokeColor=None))
    _label(d, 26, 40, 'O (pivot)', 6.0)
    for i, x in enumerate((50, 74, 98, 122)):
        d.add(Circle(x, 57, 1.8, fillColor=white, strokeColor=GREY, strokeWidth=0.7))
        _label(d, x, 66, 'ABCD'[i], 5.6)
    # balance pulling up at D
    _arrow(d, 122, 62, 122, 92, RED, w=2.2, head=7)
    _label(d, 134, 86, 'force', 6.0)
    return d

def couple_bar(color=None):
    """A bar pivoted at its centre with two equal, opposite forces at the ends."""
    d = Drawing(160, 100)
    cy = 55
    d.add(Rect(20, cy-5, 120, 10, fillColor=HexColor('#d8b98a'), strokeColor=GREY, strokeWidth=1))
    d.add(Circle(80, cy, 4, fillColor=HexColor('#555555'), strokeColor=None))
    _label(d, 80, 38, 'pivot O', 6.0)
    _arrow(d, 20, cy+16, 20, cy+44, RED, w=2.4, head=8)   # up at left end
    _arrow(d, 140, cy-16, 140, cy-44, RED, w=2.4, head=8) # down at right end
    _label(d, 20, cy+50, 'F', 7); _label(d, 140, cy-54, 'F', 7)
    _label(d, 80, 86, 'equal, opposite forces → couple', 6.0)
    return d

def two_pull(color=None):
    """A ring on a table pulled by two spring balances in opposite directions."""
    d = Drawing(165, 90)
    _table(d, 6, 160, 24)
    cy = 52
    d.add(Circle(83, cy, 9, fillColor=None, strokeColor=EDG, strokeWidth=2))  # ring
    _label(d, 83, 30, 'ring', 6.0)
    _arrow(d, 74, cy, 20, cy, RED, w=2.2, head=8)    # pull left
    _arrow(d, 92, cy, 146, cy, RED, w=2.2, head=8)   # pull right
    _label(d, 40, cy+8, 'F', 7); _label(d, 126, cy+8, 'F', 7)
    _label(d, 83, 74, 'equal, opposite → equilibrium', 5.8)
    return d

def ruler_three(color=None):
    """Metre ruler held at both ends by balances; weight acts down at centre."""
    d = Drawing(165, 110)
    topy = 92
    d.add(Line(20, topy, 145, topy, strokeColor=GREY, strokeWidth=1))  # support bar
    # two rubber-band/balance strings
    for x in (34, 131):
        d.add(Line(x, topy, x, 60, strokeColor=GREY, strokeWidth=1))
        _arrow(d, x, 52, x, 74, HexColor('#1f6fd6'), w=1.8, head=6)  # upward force
    _label(d, 34, 98, 'F1', 6.4); _label(d, 131, 98, 'F2', 6.4)
    # ruler
    d.add(Rect(26, 46, 113, 8, fillColor=HexColor('#d8b98a'), strokeColor=GREY, strokeWidth=1))
    _label(d, 83, 36, 'metre ruler', 6.0)
    _arrow(d, 83, 44, 83, 18, RED, w=2.2, head=7)   # weight down
    _label(d, 83, 10, 'weight W', 6.0)
    return d

def lamina_cog(color=None):
    """A lamina hung from a pin with a plumb line through the centre of gravity."""
    d = Drawing(150, 115)
    px, py = 75, 100
    d.add(Circle(px, py, 2.6, fillColor=GREY, strokeColor=None))  # pin
    _label(d, 95, 100, 'pin', 6.0)
    # lamina (irregular quad)
    d.add(Polygon([px, py, 40, 60, 55, 20, 110, 30, 112, 70], fillColor=HexColor('#cfe0f2'), strokeColor=EDG, strokeWidth=1))
    _label(d, 85, 48, 'lamina', 6.0)
    # plumb line vertical
    d.add(Line(px, py, px, 12, strokeColor=RED, strokeWidth=1, strokeDashArray=[3,2]))
    d.add(Circle(px, 14, 3, fillColor=RED, strokeColor=None))  # plumb bob
    d.add(Circle(px, 52, 2.6, fillColor=HexColor('#1f7a3d'), strokeColor=None))  # c.o.g
    _label(d, px+22, 52, 'centre of', 5.6); _label(d, px+22, 45, 'gravity', 5.6)
    return d

def roots_compare(color=None):
    """Monocot (fibrous) vs dicot (tap root) root systems side by side."""
    d = Drawing(160, 120)
    gl = 70  # ground line
    d.add(Line(8, gl, 152, gl, strokeColor=HexColor('#8a6d3b'), strokeWidth=1.2))
    # monocot (left) - stem + fibrous roots
    d.add(Line(40, gl, 40, gl+38, strokeColor=HexColor('#1f7a3d'), strokeWidth=2))
    for dx in (-10,-5,0,5,10):
        d.add(Line(40, gl, 40+dx, gl-28, strokeColor=HexColor('#8a5a2b'), strokeWidth=1))
    _label(d, 40, gl+46, 'Monocot', 6.6); _label(d, 40, gl-36, 'fibrous roots', 5.8)
    # dicot (right) - stem + tap root
    d.add(Line(118, gl, 118, gl+38, strokeColor=HexColor('#1f7a3d'), strokeWidth=2))
    d.add(Line(118, gl, 118, gl-30, strokeColor=HexColor('#8a5a2b'), strokeWidth=2))  # tap
    for yy,lx in ((gl-8,10),(gl-16,8),(gl-24,6)):
        d.add(Line(118, yy, 118-lx, yy-6, strokeColor=HexColor('#8a5a2b'), strokeWidth=0.8))
        d.add(Line(118, yy, 118+lx, yy-6, strokeColor=HexColor('#8a5a2b'), strokeWidth=0.8))
    _label(d, 118, gl+46, 'Dicot', 6.6); _label(d, 118, gl-40, 'tap root', 5.8)
    return d

def aquatic_o2(color=None):
    """Aquatic plant under a funnel with an inverted tube collecting gas (O2 experiment)."""
    d = Drawing(150, 125)
    # trough with water
    d.add(Rect(14, 14, 122, 56, fillColor=HexColor('#bfe0f2'), strokeColor=GREY, strokeWidth=1))
    d.add(Line(14,70,14,14,strokeColor=GREY,strokeWidth=1)); d.add(Line(136,70,136,14,strokeColor=GREY,strokeWidth=1)); d.add(Line(14,14,136,14,strokeColor=GREY,strokeWidth=1))
    _label(d, 118, 6, 'water', 6.0)
    # funnel
    d.add(Polygon([48, 36, 102, 36, 82, 60, 68, 60], fillColor=None, strokeColor=GREY, strokeWidth=1.2))
    d.add(Line(72, 60, 72, 100, strokeColor=GREY, strokeWidth=1))
    d.add(Line(78, 60, 78, 100, strokeColor=GREY, strokeWidth=1))
    # inverted tube with collected gas
    d.add(Rect(66, 78, 18, 44, rx=9, ry=9, fillColor=HexColor('#eef3f7'), strokeColor=GREY, strokeWidth=1))
    d.add(Rect(67, 100, 16, 20, fillColor=HexColor('#e8f3e8'), strokeColor=None))  # gas
    _label(d, 100, 110, 'gas (O2)', 5.8)
    # aquatic plant
    d.add(Line(60, 30, 56, 48, strokeColor=HexColor('#1f7a3d'), strokeWidth=1.4))
    d.add(Line(90, 30, 94, 48, strokeColor=HexColor('#1f7a3d'), strokeWidth=1.4))
    _label(d, 40, 26, 'aquatic plant', 5.8)
    return d

def germinate(color=None):
    """A germinating seed/seedling in a small pot of soil."""
    d = Drawing(150, 115)
    # pot
    d.add(Polygon([30, 20, 120, 20, 112, 56, 38, 56], fillColor=HexColor('#b5651d'), strokeColor=GREY, strokeWidth=1))
    d.add(Rect(34, 52, 82, 8, fillColor=HexColor('#8a5a2b'), strokeColor=None))  # soil line
    _label(d, 75, 10, 'pot with moist soil', 6.2)
    # seedling: stem + two leaves + root
    d.add(Line(75, 56, 75, 92, strokeColor=HexColor('#1f7a3d'), strokeWidth=2))
    d.add(Ellipse(66, 92, 10, 5, fillColor=HexColor('#2e9e52'), strokeColor=None))
    d.add(Ellipse(84, 92, 10, 5, fillColor=HexColor('#2e9e52'), strokeColor=None))
    d.add(Line(75, 56, 72, 40, strokeColor=HexColor('#8a5a2b'), strokeWidth=1))
    d.add(Line(75, 56, 78, 40, strokeColor=HexColor('#8a5a2b'), strokeWidth=1))
    _label(d, 100, 90, 'plumule', 5.8); _label(d, 100, 44, 'root', 5.8)
    return d

def grafting(color=None):
    """Stock (rooted) + scion joined at the cambium."""
    d = Drawing(150, 120)
    gl = 30
    d.add(Line(10, gl, 140, gl, strokeColor=HexColor('#8a6d3b'), strokeWidth=1.2))
    # stock
    d.add(Rect(66, gl, 10, 42, fillColor=HexColor('#8a5a2b'), strokeColor=GREY, strokeWidth=0.8))
    for dx in (-8,0,8):
        d.add(Line(71, gl, 71+dx, gl-16, strokeColor=HexColor('#8a5a2b'), strokeWidth=1))
    _label(d, 40, gl+30, 'stock', 6.4); _label(d, 40, gl-10, '(roots)', 5.8)
    # scion (angled twig on top) + wrap
    d.add(Line(71, gl+42, 71, gl+74, strokeColor=HexColor('#1f7a3d'), strokeWidth=3))
    d.add(Ellipse(71, gl+78, 8, 5, fillColor=HexColor('#2e9e52'), strokeColor=None))
    _label(d, 104, gl+66, 'scion', 6.4); _label(d, 104, gl+58, '(twig/bud)', 5.6)
    # join wrap
    d.add(Rect(64, gl+36, 14, 10, fillColor=None, strokeColor=RED, strokeWidth=1.4))
    _label(d, 104, gl+40, 'join (cambium)', 5.8)
    return d

def spring_water(color=None):
    """A spring balance holding an object immersed in a beaker of water."""
    d = Drawing(140, 130)
    # stand
    d.add(Line(20, 10, 20, 120, strokeColor=GREY, strokeWidth=1.4))
    d.add(Line(20, 120, 70, 120, strokeColor=GREY, strokeWidth=1.4))
    _spring_balance(d, 55, 108, 30)
    _label(d, 70, 122, 'Newton balance', 5.6)
    # thread to object
    d.add(Line(70, 101, 70, 70, strokeColor=GREY, strokeWidth=0.8))
    # beaker + water
    d.add(Rect(42, 18, 70, 46, fillColor=HexColor('#bfe0f2'), strokeColor=GREY, strokeWidth=1))
    d.add(Line(42,64,42,18,strokeColor=GREY,strokeWidth=1)); d.add(Line(112,64,112,18,strokeColor=GREY,strokeWidth=1)); d.add(Line(42,18,112,18,strokeColor=GREY,strokeWidth=1))
    d.add(Rect(60, 40, 22, 22, fillColor=HexColor('#cfe0f2'), strokeColor=EDG, strokeWidth=1))  # object
    _label(d, 100, 48, 'object', 6.0); _label(d, 77, 10, 'water', 6.0)
    return d

def utube(color=None):
    """A U-tube manometer with a balloon of compressed air on one arm."""
    d = Drawing(150, 120)
    # U shape
    d.add(Line(40, 100, 40, 40, strokeColor=GREY, strokeWidth=1.4))
    d.add(Line(40, 40, 95, 40, strokeColor=GREY, strokeWidth=1.4))
    d.add(Line(95, 100, 95, 40, strokeColor=GREY, strokeWidth=1.4))
    # water (unequal levels)
    d.add(Rect(36.5, 40, 7, 30, fillColor=HexColor('#bfe0f2'), strokeColor=None))  # X lower
    d.add(Rect(91.5, 40, 7, 48, fillColor=HexColor('#bfe0f2'), strokeColor=None))  # Y higher
    _label(d, 40, 30, 'X', 6.6); _label(d, 95, 30, 'Y', 6.6)
    # balloon on X
    d.add(Ellipse(40, 112, 12, 10, fillColor=HexColor('#e3867f'), strokeColor=RED, strokeWidth=1))
    _label(d, 40, 112, 'air', 5.6)
    _label(d, 75, 12, 'compressed air raises pressure', 5.6)
    return d

FACTORY = {
 'spring_water': spring_water,
 'utube': utube,
 'aquatic_o2': aquatic_o2,
 'germinate': germinate,
 'grafting': grafting,
 'roots_compare': roots_compare,
 'two_pull': two_pull,
 'ruler_three': ruler_three,
 'lamina_cog': lamina_cog,
 'door_moment': door_moment,
 'pivot_stick': pivot_stick,
 'couple_bar': couple_bar,
 'conductivity': conductivity,
 'lattice': lattice,
 'simple_tube': simple_tube,
 'globules_tube': globules_tube,
 'waterbath': waterbath,
 'crucible_glass': crucible_glass,
 'crucible_paper': crucible_paper,
 'tile_test': tile_test,
 'two_tubes': two_tubes,
 'newton_block': newton_block,
 'sandpaper_block': sandpaper_block,
 'stacked_blocks': stacked_blocks,
 'trolley_band': trolley_band,
 'balloon': balloon,
 'observe': observe,
 'microscope': microscope,
 'auxanometer': auxanometer,
}

def get_setup(name, color):
    fn = FACTORY.get(name)
    if not fn:
        return None
    try:
        return fn(color)
    except TypeError:
        return fn()
