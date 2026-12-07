# Rebuild: python tools/fonts/patch-pixel-font.py tools/fonts/PixelifySans.ttf apps/web/public/fonts  (needs fonttools)
"""Make OL Pixel: static Regular/Bold instances of Pixelify Sans (SIL OFL) with glyphs that read apart: C and c open
wider than O and o, 5 has a flat top (not S), 2 a flat base (not 8), B square left corners (not 8), Z a stair diagonal (not 2), 0 narrower (not O)."""
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen

src, out = sys.argv[1], sys.argv[2]

def pts(gs, name):
    p = RecordingPen(); gs[name].draw(p)
    return [a[0] for op, a in p.value if op in ("moveTo", "lineTo")]

def pts_contour(gs, name, i):
    p = RecordingPen(); gs[name].draw(p)
    cs, cur = [], []
    for op, a in p.value:
        if op in ("moveTo", "lineTo"): cur.append(a[0])
        elif op == "closePath": cs.append(cur); cur = []
    return cs[i]

def area(poly):
    return sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1])) / 2

def put(font, name, contours):
    pen = TTGlyphPen(None)
    for c in contours:
        pen.moveTo(c[0])
        for p in c[1:]: pen.lineTo(p)
        pen.closePath()
    font["glyf"][name] = pen.glyph()

for wght, style in ((400, "Regular"), (700, "Bold")):
    f = instantiateVariableFont(TTFont(src), {"wght": wght})
    gs = f.getGlyphSet(); cmap = f.getBestCmap()
    C, five = cmap[ord("C")], cmap[ord("5")]
    orient = None
    for name in (C, cmap[ord("c")]):                  # C and c: keep short terminals, open the middle
        c = pts(gs, name)
        assert len(c) == 20, len(c)
        orient = area(c) > 0
        k = round(0.18 * (c[11][1] - c[14][1]))
        c[9] = (c[9][0], c[11][1] - k); c[10] = (c[10][0], c[11][1] - k)
        c[15] = (c[15][0], c[14][1] + k); c[16] = (c[16][0], c[14][1] + k)
        put(f, name, [c])
    # B: square left corners, so it isn't an 8.
    b = pts(gs, cmap[ord("B")])
    put(f, cmap[ord("B")], [[(b[2][0], b[0][1]), (b[2][0], b[5][1])] + b[6:16], pts_contour(gs, cmap[ord("B")], 1)])
    # Z: square corners and a stair-step diagonal, so it isn't a 2.
    o = pts(gs, cmap[ord("O")])
    L, R, B0, T0, s, v = o[2][0], o[8][0], o[0][1], o[5][1], o[12][0] - o[2][0], o[1][1] - o[0][1]
    def rect(x0, y0, x1, y1):
        r = [(x0, y0), (x0, y1), (x1, y1), (x1, y0)]
        return r if (area(r) > 0) == orient else r[::-1]
    top, bot = T0 - v, B0 + v
    hgt, dx = (top - bot) / 4, (R - L - s) / 3
    z = [rect(L, top, R, T0), rect(L, B0, R, bot)]
    for i in range(4):
        x1 = R - i * dx if i < 3 else L + s
        z.append(rect(round(x1 - s), round(top - (i + 1) * hgt), round(x1), round(top - i * hgt)))
    put(f, cmap[ord("Z")], z)
    # 0: narrower than O, so the two don't look alike (a centre dot read as 8 at small sizes).
    zero = cmap[ord("0")]
    zc = [pts_contour(gs, zero, i) for i in range(2)]
    mid, d = (L + R) / 2, round(0.09 * (R - L))
    put(f, zero, [[(x + d if x < mid else x - d, y) for x, y in c] for c in zc])
    # 2: a flat base with square corners, so it isn't an 8.
    two = pts(gs, cmap[ord("2")])
    assert len(two) == 28, len(two)
    put(f, cmap[ord("2")], [[(two[2][0], two[0][1])] + two[3:22] + [(two[25][0], two[21][1]), (two[25][0], two[0][1])]])
    # 5: a flat top, so it isn't an S.
    p = pts(gs, five)
    assert len(p) == 32, len(p)
    B, Bv, L, B2v, Ls, Ln = p[0][1], p[1][1], p[2][0], p[3][1], p[4][0], p[0][0]
    Mb, Mbv, T, Tv, R, Rs, Rn = p[25][1], p[24][1], p[15][1], p[21][1], p[18][0], p[20][0], p[16][0]
    poly = [(Ln, B), (Ln, Bv), (L, Bv), (L, B2v), (Ls, B2v), (Ls, Bv), (Rs, Bv), (Rs, Mb), (L, Mb), (L, T), (R, T), (R, Tv),
            (Ls, Tv), (Ls, Mbv), (Rn, Mbv), (Rn, Mb), (R, Mb), (R, Bv), (Rn, Bv), (Rn, B)]
    if (area(poly) > 0) != orient: poly.reverse()
    put(f, five, [poly])
    for rec in f["name"].names:
        s = rec.toUnicode()
        if "Pixelify Sans" in s or "PixelifySans" in s:
            rec.string = s.replace("Pixelify Sans", "OL Pixel").replace("PixelifySans", "OLPixel")
    for nid in (2, 17):
        for rec in f["name"].names:
            if rec.nameID == nid: rec.string = style
    for t in ("STAT",):
        if t in f: del f[t]
    f["OS/2"].usWeightClass = wght
    f.save(f"{out}/OLPixel-{style}.ttf")
    print("wrote", style)
