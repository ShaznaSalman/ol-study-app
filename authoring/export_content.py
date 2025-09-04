# -*- coding: utf-8 -*-
"""Convert every chapter's Python data files into the app's JSON content format.

Output tree:  <OUT>/content/SL_OL/<SUBJ>/<GRADE>/chNN.json
              <OUT>/content/images/<SUBJ>/<GRADE>/chNN/*.png
              <OUT>/content/manifest.json
Answers are kept in a separate "answer_keys" object inside each chapter file so the
importer can load them into a table the app can never read.
"""
import sys, os, re, json, glob, importlib, shutil, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
# Chapter data lives in authoring/chapters (Grade 10) and authoring/g11work (Grade 11).
SRC_DIRS = [os.path.join(HERE, "chapters"), os.path.join(HERE, "g11work"), HERE]
for _d in reversed(SRC_DIRS):
    sys.path.insert(0, _d)
sys.path.insert(0, HERE)  # shared builders (build_paper, apparatus) come from authoring/
# Saved copies of figures whose original (temporary) folders no longer exist.
SAVED_IMAGES = os.path.join(HERE, "..", "content", "images")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "content_out")
CONTENT = os.path.join(OUT, "content")
IMAGES = os.path.join(CONTENT, "images")
os.makedirs(IMAGES, exist_ok=True)

from reportlab.graphics import renderPDF
from reportlab.lib.colors import HexColor
import pymupdf
import importlib.util as _ilu
# g11work/apparatus.py is the newest copy (a superset of authoring/apparatus.py).
_spec = _ilu.spec_from_file_location("apparatus_latest", os.path.join(HERE, "g11work", "apparatus.py"))
_app = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_app)
get_setup = _app.get_setup

SUBJ = {"Science": "SCI", "ICT": "ICT"}
problems = []

def parse_book(book):
    # "Grade 10 Science — Part I" / "Grade 10 ICT" / "Grade 11 Science — Part I"
    m = re.match(r"Grade (\d+) (Science|ICT)(?:\s*[—-]+\s*Part (I{1,2}))?", book)
    if not m:
        raise ValueError("book: " + book)
    return "G" + m.group(1), SUBJ[m.group(2)], m.group(3) or None

def parse_chapter(ch):
    m = re.match(r"(?:Chapter|Lesson) (\d+)\s*[:—-]\s*(.+)", ch)
    return int(m.group(1)), m.group(2).strip()

def copy_image(src, dest_dir, name=None):
    if src and not os.path.exists(src):
        # fall back to the copy saved by an earlier export: images/<SUBJ>/<GRADE>/chNN/<file>
        rel_dir = os.path.relpath(dest_dir, IMAGES)
        saved = os.path.join(SAVED_IMAGES, rel_dir, os.path.basename(src))
        if os.path.exists(saved):
            src = saved
    if not src or not os.path.exists(src):
        problems.append("missing image: %s" % src); return None
    os.makedirs(dest_dir, exist_ok=True)
    name = name or os.path.basename(src)
    shutil.copy2(src, os.path.join(dest_dir, name))
    return os.path.relpath(os.path.join(dest_dir, name), CONTENT).replace("\\", "/")

def render_setup(name, dest_dir):
    d = get_setup(name, '#1f4e79')
    if d is None:
        problems.append("unknown setup: " + name); return None
    os.makedirs(dest_dir, exist_ok=True)
    tmp = os.path.join(dest_dir, "setup_%s.pdf" % name)
    renderPDF.drawToFile(d, tmp)
    doc = pymupdf.open(tmp); png = os.path.join(dest_dir, "setup_%s.png" % name)
    doc[0].get_pixmap(dpi=200).save(png); doc.close(); os.remove(tmp)
    return os.path.relpath(png, CONTENT).replace("\\", "/")

def load(modname):
    try:
        return importlib.import_module(modname)
    except ModuleNotFoundError:
        return None

def convert(stem):
    """stem like 'g10sci_ch09'"""
    m = load(stem)
    spec = m.spec
    grade, subj, part = parse_book(spec["book"])
    num, title = parse_chapter(spec["chapter"])
    cid = "SL_OL.%s.%s.C%02d" % (subj, grade, num)
    img_dir = os.path.join(IMAGES, subj, grade, "ch%02d" % num)
    chapter = {"id": cid, "curriculum": "SL_OL", "subject": subj, "grade": grade, "part": part,
               "number": num, "title": title, "strands": spec.get("strands"), "medium": "en",
               "syllabus_version": "2015", "summary": spec.get("note"),
               "questions": [], "notes": None, "activities": [], "practical": None}
    keys = {}
    # ---- MCQs
    group = None; seen = set()
    for i, q in enumerate(spec.get("mcqs", []), 1):
        group = q.get("group", group)
        qid = "%s.Q%03d" % (cid, i)
        stem_t = q["q"].strip()
        if stem_t.lower() in seen: problems.append("%s duplicate MCQ: %s" % (cid, stem_t[:60]))
        seen.add(stem_t.lower())
        if not (0 <= q["ans"] < len(q["opts"])): problems.append("%s bad ans index %s" % (qid, q["ans"]))
        chapter["questions"].append({"id": qid, "kind": "mcq", "topic": group, "difficulty": 1,
                                     "stem": stem_t, "options": q["opts"], "image": None})
        keys[qid] = {"correct_index": q["ans"], "explanation": q.get("why")}
    # ---- one-word
    group = None
    for i, q in enumerate(spec.get("oneword", []), 1):
        group = q.get("group", group); qid = "%s.W%03d" % (cid, i)
        chapter["questions"].append({"id": qid, "kind": "one_word", "topic": group, "difficulty": 1,
                                     "stem": q["q"].strip(), "options": None, "image": None})
        keys[qid] = {"correct_text": q["a"]}
    # ---- structured / experiments / numericals
    group = None
    for i, q in enumerate(spec.get("experiments", []), 1):
        group = q.get("group", group); qid = "%s.S%03d" % (cid, i)
        chapter["questions"].append({"id": qid, "kind": "structured", "topic": group, "difficulty": 2,
                                     "section_title": spec.get("exp_title_short"),
                                     "stem": q["q"].strip(), "options": None, "image": None})
        keys[qid] = {"correct_text": q["a"]}
    # ---- diagram questions
    for di, d in enumerate(spec.get("diagrams", []), 1):
        rel = copy_image(d.get("img"), img_dir)
        for qi, q in enumerate(d.get("qs", []), 1):
            qid = "%s.D%02d.%02d" % (cid, di, qi)
            chapter["questions"].append({"id": qid, "kind": "diagram", "topic": None, "difficulty": 2,
                                         "stem": q["q"].strip(), "options": None, "image": rel,
                                         "image_caption": d.get("caption")})
            keys[qid] = {"correct_text": q["a"]}
    # ---- notes
    st = load(stem + "_study")
    if st:
        secs = []
        for s in st.sections:
            sec = {"heading": s["heading"], "points": s.get("points", []),
                   "equations": s.get("equations", []), "images": []}
            for (p, cap) in s.get("images", []):
                rel = copy_image(p, img_dir)
                if rel: sec["images"].append({"path": rel, "caption": cap})
            secs.append(sec)
        chapter["notes"] = {"intro": st.intro, "sections": secs}
    # ---- activities
    ac = load(stem + "_act")
    if ac:
        for a in ac.activities:
            setup = render_setup(a["setup"], img_dir) if a.get("setup") else None
            chapter["activities"].append({"title": a["title"], "aim": a["aim"], "materials": a["materials"],
                                          "steps": a["steps"], "observation": a.get("observation"),
                                          "conclusion": a.get("conclusion"), "setup_image": setup})
    # ---- practical exercises (ICT)
    pr = load(stem + "_prac")
    if pr:
        secs = []
        for s in pr.sections:
            secs.append({"heading": s["heading"], "method": s.get("method", []),
                         "worked": [{"problem": w[0], "steps": w[1], "answer": w[2]} for w in s.get("worked", [])],
                         "practice": [{"problem": p[0], "answer": p[1]} for p in s.get("practice", [])]})
        chapter["practical"] = {"intro": pr.intro, "sections": secs}
    # ---- validation
    n_mcq = sum(1 for q in chapter["questions"] if q["kind"] == "mcq")
    if n_mcq < 100: problems.append("%s has only %d MCQs" % (cid, n_mcq))
    # ---- write
    out_dir = os.path.join(CONTENT, "SL_OL", subj, grade)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "ch%02d.json" % num)
    payload = {"chapter": chapter, "answer_keys": keys}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    return {"id": cid, "subject": subj, "grade": grade, "part": part, "number": num, "title": title,
            "file": os.path.relpath(path, CONTENT).replace("\\", "/"),
            "counts": {"mcq": n_mcq, "one_word": sum(1 for q in chapter["questions"] if q["kind"] == "one_word"),
                       "structured": sum(1 for q in chapter["questions"] if q["kind"] == "structured"),
                       "diagram": sum(1 for q in chapter["questions"] if q["kind"] == "diagram"),
                       "activities": len(chapter["activities"]),
                       "notes_sections": len(chapter["notes"]["sections"]) if chapter["notes"] else 0,
                       "practical_sections": len(chapter["practical"]["sections"]) if chapter["practical"] else 0}}

stems = sorted(set(re.sub(r"_(act|study|prac)$", "", os.path.splitext(os.path.basename(f))[0])
                   for d in SRC_DIRS for f in glob.glob(os.path.join(d, "g1[01]*_ch[0-9][0-9]*.py"))))
manifest = []
for s in stems:
    try:
        manifest.append(convert(s))
    except Exception as e:
        problems.append("%s FAILED: %r" % (s, e))
manifest.sort(key=lambda c: (c["subject"], c["grade"], c["number"]))
with open(os.path.join(CONTENT, "manifest.json"), "w", encoding="utf-8") as f:
    json.dump({"curriculum": "SL_OL", "medium": "en", "chapters": manifest}, f, ensure_ascii=False, indent=1)
print("chapters:", len(manifest))
for c in manifest: print(" ", c["id"], c["title"], c["counts"])
print("problems:", len(problems))
for p in problems: print("  -", p)
