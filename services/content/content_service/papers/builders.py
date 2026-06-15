"""Adapters from database content to the existing authoring builders (reused, not rewritten).

authoring/g11work holds the newest copies of build_paper/build_study/build_practical/apparatus
(supersets of the ones in authoring/). Each builder writes a file; we return its bytes.
"""

from __future__ import annotations

import os
import sys
import tempfile
from collections.abc import Callable
from contextlib import contextmanager, nullcontext
from pathlib import Path
from typing import Any

from .fonts import register_fonts
from .scripts import unicode_scripts
from .source import ChapterContent

AUTHORING = Path(os.environ.get("AUTHORING_ROOT", Path(__file__).resolve().parents[4] / "authoring"))
for _d in (AUTHORING, AUTHORING / "g11work"):          # g11work first on sys.path
    if str(_d) not in sys.path:
        sys.path.insert(0, str(_d))

KINDS = ("questions", "answers", "notes", "activities", "practical")
# Bump when the adapters change output, so every paper is regenerated.
GENERATOR_VERSION = "1"


def _builders():
    register_fonts()
    import build_paper
    import build_practical
    import build_study
    return build_paper, build_study, build_practical


def meta(ch: ChapterContent) -> dict[str, Any]:
    book = f"{ch.grade_label} {ch.subject_name}" + (f" — Part {ch.part}" if ch.part else "")
    word = "Lesson" if ch.subject_code == "ICT" and ch.grade_label.endswith("11") else "Chapter"
    out: dict[str, Any] = {"book": book, "chapter": f"{word} {ch.number}: {ch.title}"}
    if ch.strands:
        out["strands"] = ch.strands
    return out


@contextmanager
def _chem_subscripts(ch: ChapterContent):
    """ICT text has cell references (B2) and model numbers: no automatic chemical subscripts."""
    old = os.environ.get("OL_NOSUB")
    if ch.subject_code == "ICT":
        os.environ["OL_NOSUB"] = "1"
    else:
        os.environ.pop("OL_NOSUB", None)
    try:
        yield
    finally:
        if old is None:
            os.environ.pop("OL_NOSUB", None)
        else:
            os.environ["OL_NOSUB"] = old


def _with_groups(items: list[dict[str, Any]], make: Callable[[dict[str, Any]], dict[str, Any]]) -> list[dict[str, Any]]:
    """The builders print a group heading where 'group' is set: only on the first of each topic run."""
    out, last = [], None
    for q in items:
        row = make(q)
        if q.get("topic") and q["topic"] != last:
            row["group"] = q["topic"]
        last = q.get("topic") or last
        out.append(row)
    return out


def question_spec(ch: ChapterContent, image: Callable[[str], str | None]) -> dict[str, Any]:
    by_kind: dict[str, list[dict[str, Any]]] = {"mcq": [], "one_word": [], "structured": [], "diagram": []}
    for q in ch.questions:
        by_kind[q["kind"]].append(q)
    spec = meta(ch)
    if ch.summary:
        spec["note"] = ch.summary
    spec["mcqs"] = _with_groups(by_kind["mcq"], lambda q: {"q": q["stem"], "opts": q["options"], "ans": q["correct_index"]})
    spec["oneword"] = _with_groups(by_kind["one_word"], lambda q: {"q": q["stem"], "a": q["correct_text"] or ""})
    spec["experiments"] = _with_groups(by_kind["structured"], lambda q: {"q": q["stem"], "a": q["correct_text"] or ""})
    diagrams: list[dict[str, Any]] = []
    for q in by_kind["diagram"]:
        if not diagrams or diagrams[-1]["_path"] != q["image_path"]:
            local = image(q["image_path"]) if q["image_path"] else None
            diagrams.append({"_path": q["image_path"], "img": local or "", "caption": q.get("image_caption"), "qs": []})
        diagrams[-1]["qs"].append({"q": q["stem"], "a": q["correct_text"] or ""})
    for d in diagrams:
        d.pop("_path")
    spec["diagrams"] = diagrams
    return spec


def _tmp_pdf() -> str:
    fd, path = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    return path


def _run(write: Callable[[str], None]) -> bytes:
    path = _tmp_pdf()
    try:
        write(path)
        return Path(path).read_bytes()
    finally:
        os.unlink(path)


def build_kind(kind: str, ch: ChapterContent, image: Callable[[str], str | None]) -> bytes | None:
    """PDF bytes for one kind, or None when the chapter has nothing of that kind."""
    build_paper, build_study, build_practical = _builders()
    scripts = unicode_scripts([build_paper, build_study, build_practical]) if ch.medium in ("si", "ta") else nullcontext()
    with _chem_subscripts(ch), scripts:
        if kind in ("questions", "answers"):
            if not any(q["kind"] == "mcq" for q in ch.questions):
                return None
            spec = question_spec(ch, image)
            if kind == "questions":
                # build() writes the answers file too; only the questions file is kept here.
                answers_tmp = _tmp_pdf()
                try:
                    return _run(lambda p: build_paper.build(spec, p, answers_tmp))
                finally:
                    os.unlink(answers_tmp)
            S = build_paper.styles()

            def answers(p: str) -> None:
                doc = build_paper._doc(p, spec)
                story = build_paper._title(spec, S, "Answer Key", show_name_line=False)
                story += build_paper._answers(spec, S, standalone=True)
                doc.build(story)
            return _run(answers)

        if kind == "notes":
            if not ch.notes or not ch.notes.get("sections"):
                return None
            sections = []
            for s in ch.notes["sections"]:
                imgs = [(image(i["path"]) or "", i.get("caption") or "") for i in s.get("images", [])]
                eqs = [{k: v for k, v in e.items() if v is not None} for e in s.get("equations", [])]
                sections.append({"heading": s["heading"], "points": s.get("points", []), "equations": eqs, "images": imgs})
            return _run(lambda p: build_study.build_notes_twocol(meta(ch), ch.notes.get("intro", ""), sections, p))

        if kind == "activities":
            if not ch.activities:
                return None
            acts = []
            for a in ch.activities:
                local = image(a["setup_image"]) if a.get("setup_image") else None
                acts.append({"title": a["title"], "aim": a["aim"], "materials": a["materials"], "steps": a["steps"],
                             "observation": a.get("observation") or "", "conclusion": a.get("conclusion") or "",
                             "setup": local})
            original = build_study.get_setup
            # The database stores the set-up drawing as a rendered PNG; show that image in the card.
            build_study.get_setup = lambda path, _color: _setup_image(path)
            try:
                return _run(lambda p: build_study.build_activities_rich(meta(ch), acts, p))
            finally:
                build_study.get_setup = original

        if kind == "practical":
            if not ch.practical or not ch.practical.get("sections"):
                return None
            sections = [{"heading": s["heading"], "method": s.get("method", []),
                         "worked": [(w["problem"], w["steps"], w["answer"]) for w in s.get("worked", [])],
                         "practice": [(p["problem"], p["answer"]) for p in s.get("practice", [])]}
                        for s in ch.practical["sections"]]
            return _run(lambda p: build_practical.build_practical(meta(ch), ch.practical.get("intro", ""), sections, p))
    raise ValueError(f"unknown kind {kind}")


def _setup_image(path: str | None):
    if not path or not os.path.exists(path):
        return None
    from reportlab.lib.utils import ImageReader
    from reportlab.platypus import Image

    iw, ih = ImageReader(path).getSize()
    w = 170.0                                   # the set-up column is 190 pt wide
    h = w * ih / iw
    if h > 200:
        w, h = w * 200 / h, 200.0
    return Image(path, width=w, height=h)
