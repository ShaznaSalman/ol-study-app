"""Validate the content/ tree before anything is imported.

Usage: python -m content_service.validate [--root ../../content] [--chapter SL_OL.SCI.G10.C09]
Needs no secrets, so CI can run it on every pull request.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

from pydantic import ValidationError

from .models import ChapterFile, Manifest

MIN_ACTIVE_MCQS = 100
FILE_RE = re.compile(r"^(?P<cur>[A-Z_]+)/(?P<subj>[A-Z]+)/(?P<grade>G\d+)/ch(?P<num>\d{2})\.json$")


@dataclass
class Report:
    chapter_id: str
    file: str
    errors: list[str] = field(default_factory=list)
    data: ChapterFile | None = None

    @property
    def ok(self) -> bool:
        return not self.errors


def _norm(text: str) -> str:
    return " ".join(text.split()).casefold()


def validate_file(root: Path, rel_file: str) -> Report:
    """Validate one chapter file. Every message names the chapter so CI output is self-explanatory."""
    path = root / rel_file
    rep = Report(chapter_id=rel_file, file=rel_file)
    m = FILE_RE.match(rel_file.replace("\\", "/"))
    if not m:
        rep.errors.append(f"{rel_file}: file path must look like SL_OL/SCI/G10/ch09.json")
        return rep
    expected_id = f"{m['cur']}.{m['subj']}.{m['grade']}.C{m['num']}"
    rep.chapter_id = expected_id
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
        data = ChapterFile.model_validate(raw)
    except FileNotFoundError:
        rep.errors.append(f"{expected_id}: file {rel_file} not found")
        return rep
    except (json.JSONDecodeError, ValidationError) as exc:
        rep.errors.append(f"{expected_id}: does not match the content format: {exc}")
        return rep
    rep.data = data
    ch = data.chapter
    err = rep.errors.append

    if ch.id != expected_id:
        err(f"{expected_id}: chapter id {ch.id} does not match its file {rel_file}")
    if (ch.curriculum, ch.subject, ch.grade, ch.number) != (m["cur"], m["subj"], m["grade"], int(m["num"])):
        err(f"{expected_id}: curriculum/subject/grade/number do not match the file path")

    mcqs = [q for q in ch.questions if q.kind == "mcq"]
    if len(mcqs) < MIN_ACTIVE_MCQS:
        err(f"{expected_id}: has {len(mcqs)} MCQs; at least {MIN_ACTIVE_MCQS} are required")

    seen_ids: set[str] = set()
    seen_stems: dict[str, str] = {}
    for q in ch.questions:
        if q.id in seen_ids:
            err(f"{expected_id}: duplicate question id {q.id}")
        seen_ids.add(q.id)
        if not q.id.startswith(expected_id + "."):
            err(f"{expected_id}: question id {q.id} does not belong to this chapter")
        if not q.stem.strip():
            err(f"{expected_id}: {q.id} has an empty stem")
        # Same wording in the same question format is a duplicate (an MCQ and a one-word
        # question may legitimately share a stem).
        norm = q.kind + "|" + _norm(q.stem)
        if norm in seen_stems:
            err(f"{expected_id}: duplicate stem in {q.id} and {seen_stems[norm]} (ignoring case and spaces)")
        else:
            seen_stems[norm] = q.id
        if q.kind == "mcq":
            if q.options is None or len(q.options) != 4:
                err(f"{expected_id}: {q.id} must have exactly 4 options (has {len(q.options or [])})")
            elif len({" ".join(o.split()) for o in q.options}) != 4:  # case matters: TT vs tt
                err(f"{expected_id}: {q.id} has two options that are the same")
        elif q.options is not None:
            err(f"{expected_id}: {q.id} is {q.kind} and must not have options")
        if q.image and not (root / q.image).is_file():
            err(f"{expected_id}: {q.id} image {q.image} is missing")

        key_ = data.answer_keys.get(q.id)
        if key_ is None:
            err(f"{expected_id}: {q.id} has no answer key")
            continue
        if q.kind == "mcq":
            n = len(q.options or [])
            if key_.correct_index is None or not 0 <= key_.correct_index < n:
                err(f"{expected_id}: {q.id} answer index {key_.correct_index} is outside its {n} options")
        elif not (key_.correct_text or "").strip():
            err(f"{expected_id}: {q.id} needs a correct_text answer")

    for kid in data.answer_keys:
        if kid not in seen_ids:
            err(f"{expected_id}: answer key {kid} has no question")

    for img in images_of(data):
        if not (root / img).is_file():
            err(f"{expected_id}: image {img} is missing")
    return rep


def images_of(data: ChapterFile) -> list[str]:
    """Every image path a chapter refers to (relative to the content root), without duplicates."""
    ch = data.chapter
    paths = [q.image for q in ch.questions if q.image]
    if ch.notes:
        paths += [im.path for s in ch.notes.sections for im in s.images]
    paths += [a.setup_image for a in ch.activities if a.setup_image]
    return list(dict.fromkeys(paths))


def load_manifest(root: Path) -> Manifest:
    return Manifest.model_validate(json.loads((root / "manifest.json").read_text(encoding="utf-8")))


def validate_tree(root: Path, chapter_id: str | None = None) -> list[Report]:
    manifest = load_manifest(root)
    entries = [e for e in manifest.chapters if chapter_id in (None, e.id)]
    if chapter_id and not entries:
        rep = Report(chapter_id=chapter_id, file="-", errors=[f"{chapter_id}: not listed in manifest.json"])
        return [rep]
    reports = []
    for e in entries:
        rep = validate_file(root, e.file)
        if rep.data and rep.ok:
            got = {k: sum(1 for q in rep.data.chapter.questions if q.kind == k)
                   for k in ("mcq", "one_word", "structured", "diagram")}
            want = {k: getattr(e.counts, k) for k in got}
            if got != want:
                rep.errors.append(f"{e.id}: question counts {got} differ from manifest.json {want}")
        reports.append(rep)
    return reports


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default="../../content")
    ap.add_argument("--chapter")
    args = ap.parse_args(argv)
    reports = validate_tree(Path(args.root), args.chapter)
    bad = [r for r in reports if not r.ok]
    for r in reports:
        print(("OK   " if r.ok else "FAIL ") + r.chapter_id)
        for e in r.errors:
            print("     - " + e)
    print(f"{len(reports)} chapter(s), {len(bad)} with errors")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
