# -*- coding: utf-8 -*-
"""Generate all four PDFs for one G11 Science chapter and print a quick audit.
Usage: python gen_chapter.py <NN> "<Title>" [Part I|Part II] [drawscript.py]"""
import sys, os, subprocess, collections, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
nn, title = sys.argv[1], sys.argv[2]
part = sys.argv[3] if len(sys.argv) > 3 else "Part I"
draw = sys.argv[4] if len(sys.argv) > 4 else None
roman = "I" if part == "Part I" else "II"
OUT = r"c:/Users/Shazna Salman/OneDrive/Desktop/OL classes/Question Papers/Grade 11 Science %s" % part
os.makedirs(OUT, exist_ok=True)
N = "G11-Sci-%s - Chapter %s - %s" % (roman, nn, title)
stem = "g11sci_ch%s" % nn
py = sys.executable
if draw:
    subprocess.run([py, os.path.join(HERE, draw)], check=True, cwd=HERE)
subprocess.run([py, os.path.join(HERE, stem + ".py"), os.path.join(OUT, N + ".pdf"), os.path.join(OUT, N + " - ANSWERS.pdf")], check=True, cwd=HERE)
if os.path.exists(os.path.join(HERE, stem + "_act.py")):
    subprocess.run([py, os.path.join(HERE, stem + "_act.py"), os.path.join(OUT, N + " - Activities.pdf")], check=True, cwd=HERE)
subprocess.run([py, os.path.join(HERE, stem + "_study.py"), os.path.join(OUT, N + " - Short Notes.pdf")], check=True, cwd=HERE)
m = importlib.import_module(stem)
q = m.spec['mcqs']
bad = [x['q'][:50] for x in q if len(x['opts']) != 4 or len(set(o.lower() for o in x['opts'])) < 4 or not 0 <= x['ans'] < 4]
print("AUDIT mcq=%d unique=%d letters=%s bad=%s oneword=%d exp=%d" % (
    len(q), len({x['q'].strip().lower() for x in q}), dict(sorted(collections.Counter(x['ans'] for x in q).items())), bad,
    len(m.spec.get('oneword', [])), len(m.spec.get('experiments', []))))
import pymupdf
for suffix in ("", " - ANSWERS", " - Activities", " - Short Notes"):
    f = os.path.join(OUT, N + suffix + ".pdf")
    if os.path.exists(f):
        d = pymupdf.open(f)
        txt = "".join(p.get_text() for p in d)
        odd = sorted({c for c in txt if ord(c) > 0x24F and c not in "\u2013\u2014\u2018\u2019\u201c\u201d\u2022\u2192\u2026\u2264\u2265\u2212\u03bb\u03c1\u03a9\u2126\u00d7\u00b0"})
        print("  %-14s pages=%d odd=%s caret=%d" % (suffix or "paper", len(d), odd, txt.count("^")))
        if suffix == " - Short Notes":
            for i in range(len(d)):
                d[i].get_pixmap(dpi=58).save(os.path.join(HERE, "chk_notes_%d.png" % i))
        if suffix == " - Activities":
            d[0].get_pixmap(dpi=50).save(os.path.join(HERE, "chk_act.png"))
