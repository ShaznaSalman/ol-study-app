"""Cut the companions (Jelly for Kemi, Robo for Fiz, Moss for Bino) out of their sheets.

    Robo, Jelly <- "Robot and Jelly Companion Sprite Sheet.png"
    Moss        <- "Moss the Frog Sprite Sheet.png"

Usage: python authoring/sprites/cut_companions.py "<folder with the sheets>" apps/web/public/sprites
Writes {robo,jelly,moss}.png: 6 columns x 2 rows of equal, bottom-aligned cells, in the order of POSES,
reduced to 128 colours, plus companions-preview.png next to the output folder.
If a cell size changes, update COMPANIONS in apps/web/src/lib/mascots.ts and bump VERSION in public/sw.js.
"""
import sys
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image

SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

# The 12 poses every companion has, in atlas order (mascots.ts uses the same order).
POSES = ["idle", "idle2", "happy", "excited", "sad", "thinking", "confused", "cheer", "clap", "idea", "wave", "love"]

ROBOT_SHEET = "Robot and Jelly Companion Sprite Sheet.png"
# Each sheet: rows (band (y0, y1, x0, x1) without the labels, and its figures' names from left to right),
# which figure is used for each pose, and how different from the panel a pixel must be to count as the
# figure (lower for see-through Jelly). Poses come from rows drawn at the same size.
SHEETS = {
    "robo": (ROBOT_SHEET, [
        ((52, 172, 1048, 1522), ["Happy", "Excited", "Laugh", "Love", "Surprised"]),
        ((196, 316, 1048, 1522), ["Confused", "Thinking", "Shy", "Angry", "Sleepy"]),
        ((384, 518, 810, 1525), ["Talk", "Point", "Wave", "Nod", "ShakeHead", "Cheer", "Clap", "Idea"]),
    ], {"idle": "Nod", "idle2": "Point", "happy": "Happy", "excited": "Excited", "sad": "ShakeHead", "thinking": "Thinking",
        "confused": "Confused", "cheer": "Cheer", "clap": "Clap", "idea": "Idea", "wave": "Wave", "love": "Love"}, 70),
    "jelly": (ROBOT_SHEET, [
        ((598, 762, 305, 1045), ["Idle", "Float", "LookLeft", "LookRight", "IdleHappy", "IdleSleepy", "Sad"]),
        ((600, 702, 1058, 1522), ["Happy", "Excited", "Love", "Surprised", "Confused"]),
        ((722, 812, 1058, 1522), ["Thinking", "Shy", "Angry", "Dizzy", "Sleepy"]),
        ((866, 972, 15, 795), ["Float2", "Swim", "Dash", "Spin", "Rise", "Fall", "Rest", "CurlUp"]),
        ((898, 975, 805, 1525), ["Talk", "Heal", "Follow", "Glow", "Explore", "Hide", "Surprise", "Idea"]),
    ], {"idle": "Float2", "idle2": "Rise", "happy": "Happy", "excited": "Excited", "sad": "Dizzy", "thinking": "Thinking",
        "confused": "Confused", "cheer": "Spin", "clap": "Swim", "idea": "Idea", "wave": "Follow", "love": "Love"}, 38),
    "moss": ("Moss the Frog Sprite Sheet.png", [
        ((52, 150, 855, 1302), ["Happy", "Excited", "Laugh", "Love", "Surprised"]),
        ((182, 288, 855, 1302), ["Confused", "Thinking2", "Sleepy", "Sad", "Shy"]),
        ((345, 456, 712, 1302), ["Look", "Point", "Wave", "Nod", "ShakeHead", "Cheer", "Clap", "Idea"]),
    ], {"idle": "Look", "idle2": "Nod", "happy": "Happy", "excited": "Excited", "sad": "Sad", "thinking": "Thinking2",
        "confused": "Confused", "cheer": "Cheer", "clap": "Clap", "idea": "Idea", "wave": "Wave", "love": "Love"}, 70),
}


def label(mask):
    h, w = mask.shape
    lab = np.zeros((h, w), np.int32)
    sizes = []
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


def foreground(rgb, threshold):
    border = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    bg = np.median(border, axis=0)
    return np.abs(rgb.astype(int) - bg).sum(axis=2) > threshold


def split(mask, n):
    """Column ranges of the n figures: runs of non-empty columns, merging the closest until n remain."""
    cols = mask.sum(axis=0) > 2
    runs, start = [], None
    for x, on in enumerate(cols):
        if on and start is None:
            start = x
        elif not on and start is not None:
            runs.append((start, x)); start = None
    if start is not None:
        runs.append((start, len(cols)))
    runs = [r for r in runs if r[1] - r[0] >= 10]
    while len(runs) > n:
        gaps = [runs[i + 1][0] - runs[i][1] for i in range(len(runs) - 1)]
        i = int(np.argmin(gaps))
        runs[i:i + 2] = [(runs[i][0], runs[i + 1][1])]
    if len(runs) != n:
        w = mask.shape[1] / n
        runs = [(int(i * w), int((i + 1) * w)) for i in range(n)]
    return runs


def cut(img, box, n, threshold):
    y0, y1, x0, x1 = box
    band = img[y0:y1, x0:x1]
    fg = foreground(band[..., :3], threshold)
    frames = []
    for a, b in split(fg, n):
        a, b = max(a - 3, 0), min(b + 3, band.shape[1])
        cell, m = band[:, a:b], fg[:, a:b]
        lab, sizes = label(m)
        big = max(sizes)
        w = cell.shape[1]

        def wanted(i, s):
            if s < big * 0.1:
                return False
            xs = np.nonzero((lab == i + 1).any(axis=0))[0]
            edge = xs[0] <= 1 or xs[-1] >= w - 2
            central = xs[-1] > w * 0.3 and xs[0] < w * 0.7
            return not (edge and s != big and not central)
        keep = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if wanted(i, s)])
        outside, _ = label(~keep)
        border = set(np.unique(np.concatenate([outside[0], outside[-1], outside[:, 0], outside[:, -1]]))) - {0}
        solid = ~np.isin(outside, list(border))
        ys, xs = np.nonzero(solid)
        sub = cell[ys.min():ys.max() + 1, xs.min():xs.max() + 1, :3]
        alpha = (solid[ys.min():ys.max() + 1, xs.min():xs.max() + 1] * 255).astype(np.uint8)
        frames.append(np.dstack([sub, alpha]))
    return frames


previews = []
for name, (file, rows, pick, threshold) in SHEETS.items():
    img = np.array(Image.open(SRC / file).convert("RGBA"))
    named = {}
    for box, names in rows:
        named.update(zip(names, cut(img, box, len(names), threshold)))
    frames = [named[pick[p]] for p in POSES]
    cw = max(f.shape[1] for f in frames) + 4
    ch = max(f.shape[0] for f in frames) + 4
    atlas = Image.new("RGBA", (cw * 6, ch * 2), (0, 0, 0, 0))
    for i, f in enumerate(frames):
        atlas.paste(Image.fromarray(f), ((i % 6) * cw + (cw - f.shape[1]) // 2, (i // 6) * ch + ch - 2 - f.shape[0]))
    atlas.quantize(colors=128, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(OUT / f"{name}.png", optimize=True)
    print(name, "cell", cw, ch, "atlas", atlas.size)
    previews.append(atlas)

prev = Image.new("RGBA", (max(p.width for p in previews), sum(p.height for p in previews)), (40, 40, 60, 255))
y = 0
for p in previews:
    prev.alpha_composite(p, (0, y)); y += p.height
prev.save(OUT.parent / "companions-preview.png")
