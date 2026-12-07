"""Cut the Science guides' full-body frames out of their character sheets, one atlas each.

    Kemi (chemistry) <- "Pastel Pixel Scientist Sprite Sheet.png"
    Fiz   (physics)   <- "Engineer RPG Sprite Sheet.png"
    Bino  (biology)   <- "Pastel Pixel Biologist Sprite Sheet.png"

Usage: python authoring/sprites/cut_mascots.py "<folder with the sheets>" apps/web/public/sprites
Writes {kemi,fiz,bino}.png: 8 columns x 4 rows of equal, bottom-aligned cells (rows: idle poses,
interactions, misc, movement), reduced to 128 colours, plus preview.png next to the output folder.
If a cell size changes, update `cell` in apps/web/src/lib/mascots.ts and bump VERSION in public/sw.js.
"""
import sys
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image

SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

# Rows of 8 full-body frames: (y0, y1, x0, x1) bands that exclude the text labels below.
SAME_LAYOUT = {  # Engineer and Biologist sheets, 1312 x 1199
    "idle":    (55, 216, 266, 884),
    "action":  (335, 474, 12, 684),
    "interact": (330, 470, 686, 1306),
    "misc":    (920, 1082, 12, 684),
}
SHEETS = {
    "kemi": ("Pastel Pixel Scientist Sprite Sheet.png", {
        "idle":    (38, 198, 284, 972, "even"),
        "action":  (296, 430, 20, 775),
        "interact": (300, 430, 782, 1528),
        "misc":    (815, 956, 20, 775),
    }),
    "fiz": ("Engineer RPG Sprite Sheet.png", SAME_LAYOUT),
    "bino": ("Pastel Pixel Biologist Sprite Sheet.png", SAME_LAYOUT),
}
ROW_ORDER = ["idle", "interact", "misc", "action"]
# Section header tags and panel edges to ignore (x0, y0, x1, y1 in sheet pixels).
ERASE = {
    "kemi": [(0, 270, 150, 312), (775, 270, 910, 314), (0, 800, 150, 842), (770, 280, 790, 1024), (0, 0, 24, 1024), (850, 305, 895, 340)],
    "fiz": [(0, 300, 110, 350), (680, 290, 820, 332), (0, 890, 150, 935), (0, 0, 18, 1199), (676, 300, 692, 1199)],
}
ERASE["bino"] = ERASE["fiz"]


def label(mask: np.ndarray) -> tuple[np.ndarray, list[int]]:
    """4-connected components; returns label image and sizes (index = label - 1)."""
    h, w = mask.shape
    lab = np.zeros((h, w), np.int32)
    sizes: list[int] = []
    for y0, x0 in zip(*np.nonzero(mask)):
        if lab[y0, x0]:
            continue
        n = len(sizes) + 1
        lab[y0, x0] = n
        q, count = deque([(y0, x0)]), 0
        while q:
            y, x = q.popleft()
            count += 1
            for yy, xx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if 0 <= yy < h and 0 <= xx < w and mask[yy, xx] and not lab[yy, xx]:
                    lab[yy, xx] = n
                    q.append((yy, xx))
        sizes.append(count)
    return lab, sizes


def foreground(rgb: np.ndarray) -> np.ndarray:
    """Pixels that differ from the panel colour (sampled from the band's border)."""
    border = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    bg = np.median(border, axis=0)
    dist = np.abs(rgb.astype(int) - bg).sum(axis=2)
    return dist > 60


def split8(mask: np.ndarray) -> list[tuple[int, int]]:
    """Split a band into 8 column ranges using empty columns; fall back to an even split."""
    cols = mask.sum(axis=0) > 2
    runs, start = [], None
    for x, on in enumerate(cols):
        if on and start is None:
            start = x
        elif not on and start is not None:
            runs.append((start, x)); start = None
    if start is not None:
        runs.append((start, len(cols)))
    # Merge tiny runs (sparkles) into neighbours, then keep the 8 widest.
    runs = [r for r in runs if r[1] - r[0] >= 12]
    while len(runs) > 8:  # merge the closest pair
        gaps = [runs[i + 1][0] - runs[i][1] for i in range(len(runs) - 1)]
        i = int(np.argmin(gaps))
        runs[i:i + 2] = [(runs[i][0], runs[i + 1][1])]
    if len(runs) != 8:
        w = mask.shape[1] / 8
        runs = [(int(i * w), int((i + 1) * w)) for i in range(8)]
    return runs


def cut(img: np.ndarray, box, erase) -> list[np.ndarray]:
    y0, y1, x0, x1 = box[:4]
    even = len(box) > 4
    band = img[y0:y1, x0:x1]
    fg = foreground(band[..., :3])
    for ex0, ey0, ex1, ey1 in erase:
        fg[max(ey0 - y0, 0):max(ey1 - y0, 0), max(ex0 - x0, 0):max(ex1 - x0, 0)] = False
    frames = []
    cols = [(int(i * fg.shape[1] / 8), int((i + 1) * fg.shape[1] / 8)) for i in range(8)] if even else split8(fg)
    for a, b in cols:
        if not even:
            a, b = max(a - 3, 0), min(b + 3, band.shape[1])
        cell, m = band[:, a:b], fg[:, a:b]
        lab, sizes = label(m)
        if not sizes:
            frames.append(np.zeros((8, 8, 4), np.uint8)); continue
        big = max(sizes)
        w = cell.shape[1]
        def wanted(i: int, s: int) -> bool:
            if s < big * 0.12:
                return False
            xs = np.nonzero((lab == i + 1).any(axis=0))[0]
            edge = xs[0] <= 1 or xs[-1] >= w - 2
            central = xs[-1] > w * 0.3 and xs[0] < w * 0.7
            return not (edge and s != big and not central)  # a neighbour's sliver
        keep = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if wanted(i, s)])
        # fill holes inside the figure: anything not reachable from the border is kept
        outside, _ = label(~keep)
        border_labels = set(np.unique(np.concatenate([outside[0], outside[-1], outside[:, 0], outside[:, -1]]))) - {0}
        solid = ~np.isin(outside, list(border_labels))
        ys, xs = np.nonzero(solid)
        sub = cell[ys.min():ys.max() + 1, xs.min():xs.max() + 1, :3]
        alpha = (solid[ys.min():ys.max() + 1, xs.min():xs.max() + 1] * 255).astype(np.uint8)
        frames.append(np.dstack([sub, alpha]))
    return frames


def pack(name: str, frames: list[np.ndarray]) -> Image.Image:
    cw = max(f.shape[1] for f in frames) + 4
    ch = max(f.shape[0] for f in frames) + 4
    atlas = Image.new("RGBA", (cw * 8, ch * 4), (0, 0, 0, 0))
    for i, f in enumerate(frames):
        im = Image.fromarray(f)
        cx, cy = (i % 8) * cw, (i // 8) * ch
        atlas.paste(im, (cx + (cw - f.shape[1]) // 2, cy + ch - 2 - f.shape[0]))  # bottom-centred
    atlas.quantize(colors=128, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(OUT / f"{name}.png", optimize=True)
    print(name, "cell", cw, ch, "atlas", atlas.size)
    return atlas


previews = []
for name, (file, boxes) in SHEETS.items():
    img = np.array(Image.open(SRC / file).convert("RGBA"))
    frames = [f for row in ROW_ORDER for f in cut(img, boxes[row], ERASE[name])]
    previews.append(pack(name, frames))

w = max(p.width for p in previews)
prev = Image.new("RGBA", (w, sum(p.height for p in previews)), (40, 40, 60, 255))
y = 0
for p in previews:
    prev.alpha_composite(p, (0, y)); y += p.height
prev.save(OUT.parent / "preview.png")
