"""Past papers (stage 13).

Format: content/SL_OL/past_papers/<SUBJECT>/<YEAR>-<MEDIUM>-paper1.json
    {"paper": {"id": "SL_OL.SCI.PP2022.EN", "subject": "SL_OL.SCI", "year": 2022, "medium": "en", "duration_min": 60},
     "reviewed_by": "<second person who checked the chapter mapping>",
     "questions": [40 items in official order: {"id": "SL_OL.SCI.PP2022.EN.Q01", "stem", "options": [4],
                   "image"?, "image_caption"?, "chapter_id": "SL_OL.SCI.G10.C05", "topic"?}],
     "answer_keys": {"SL_OL.SCI.PP2022.EN.Q01": {"correct_index": 2, "explanation"?: "..."}}}
Question text is typed exactly as published (public examination material, attributed to the
Department of Examinations, Sri Lanka); it is never edited afterwards.

    python -m content_service.past_papers validate [--root ../../content]
    python -m content_service.past_papers import [--publish]
    python -m content_service.past_papers upload-pdf --paper SL_OL.SCI.PP2022.EN --kind paper2|marking_scheme --pdf file.pdf
    python -m content_service.past_papers report      # past-paper questions per chapter
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError

from .settings import load_settings
from .supabase_client import SupabaseClient, SupabaseError
from .validate import load_manifest

ATTRIBUTION = "Department of Examinations, Sri Lanka"
CHAPTER_RE = re.compile(r"^[A-Z_]+\.[A-Z]+\.G\d+\.C\d{2}$")


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class PaperInfo(_Strict):
    id: str = Field(pattern=r"^[A-Z_]+\.[A-Z]+\.PP\d{4}\.(EN|SI|TA)$")
    subject: str
    year: int = Field(ge=1990, le=2100)
    medium: Literal["en", "si", "ta"]
    duration_min: int = Field(60, ge=10, le=240)


class PastQuestion(_Strict):
    id: str
    stem: str = Field(min_length=1)
    options: list[str]
    image: str | None = None
    image_caption: str | None = None
    chapter_id: str
    topic: str | None = None


class PastKey(_Strict):
    correct_index: int
    explanation: str | None = None


class PastPaperFile(_Strict):
    paper: PaperInfo
    reviewed_by: str = Field(min_length=2)
    questions: list[PastQuestion]
    answer_keys: dict[str, PastKey]


def validate_paper(path: Path, known_chapters: set[str]) -> tuple[PastPaperFile | None, list[str]]:
    try:
        data = PastPaperFile.model_validate(json.loads(path.read_text(encoding="utf-8")))
    except json.JSONDecodeError as exc:
        return None, [f"{path.name}: not valid JSON ({exc})"]
    except ValidationError as exc:
        return None, [f"{path.name}: {'.'.join(str(p) for p in e['loc'])}: {e['msg']}" for e in exc.errors()]
    errors: list[str] = []
    p = data.paper
    if len(data.questions) != 40:
        errors.append(f"{p.id}: Paper I must have exactly 40 questions, found {len(data.questions)}")
    if p.id.split(".")[-1].lower() != p.medium:
        errors.append(f"{p.id}: id medium does not match {p.medium}")
    if path.name != f"{p.year}-{p.medium}-paper1.json":
        errors.append(f"{path.name}: file name should be {p.year}-{p.medium}-paper1.json")
    seen: set[str] = set()
    for n, q in enumerate(data.questions, 1):
        want = f"{p.id}.Q{n:02d}"
        if q.id != want:
            errors.append(f"{q.id}: expected id {want} (official order)")
        if not q.chapter_id:
            errors.append(f"{q.id}: no chapter_id")
        elif not CHAPTER_RE.match(q.chapter_id) or q.chapter_id not in known_chapters:
            errors.append(f"{q.id}: unknown chapter_id {q.chapter_id}")
        elif not q.chapter_id.startswith(p.subject + "."):
            errors.append(f"{q.id}: chapter {q.chapter_id} is not in {p.subject}")
        if len(q.options) != 4:
            errors.append(f"{q.id}: needs 4 options, has {len(q.options)}")
        if q.image and not (path.parents[3] / q.image).is_file():
            errors.append(f"{q.id}: image {q.image} not found")
        key = data.answer_keys.get(q.id)
        if key is None:
            errors.append(f"{q.id}: no answer key")
        elif not 0 <= key.correct_index < len(q.options):
            errors.append(f"{q.id}: answer index {key.correct_index} out of range")
        norm = " ".join(q.stem.lower().split())
        if norm in seen:
            errors.append(f"{q.id}: duplicate stem")
        seen.add(norm)
    extra = set(data.answer_keys) - {q.id for q in data.questions}
    if extra:
        errors.append(f"{p.id}: answer keys for unknown questions {sorted(extra)[:3]}")
    return data, errors


def pending_review(p: PastPaperFile) -> bool:
    """A paper whose chapter mapping no second person has checked yet: it may be imported, not published."""
    return p.reviewed_by.strip().upper().startswith("PENDING")


def paper_images(p: PastPaperFile) -> list[str]:
    """The diagrams a paper's questions show (relative to the content root), without duplicates."""
    return list(dict.fromkeys(q.image for q in p.questions if q.image))


def paper_files(root: Path) -> list[Path]:
    return sorted((root / "SL_OL" / "past_papers").glob("*/*-paper1.json"))


def validate_all(root: Path) -> tuple[list[PastPaperFile], list[str]]:
    known = {c.id for c in load_manifest(root).chapters}
    papers, errors = [], []
    for f in paper_files(root):
        data, errs = validate_paper(f, known)
        errors += errs
        if data and not errs:
            papers.append(data)
    return papers, errors


def chapter_report(papers: list[PastPaperFile]) -> Counter[str]:
    """How many past-paper questions each chapter has: which chapters the examiners favour."""
    return Counter(q.chapter_id for p in papers for q in p.questions)


def upload_pdf(client: SupabaseClient, paper_id: str, kind: Literal["paper2", "marking_scheme"], pdf: bytes, year: int, medium: str) -> None:
    if not pdf.startswith(b"%PDF-"):
        raise ValueError("not a PDF")
    path = f"past/{paper_id}-{kind}.pdf"
    client.upload("papers", path, pdf, "application/pdf")
    db_kind = "past_paper" if kind == "paper2" else "marking_scheme"
    existing = client.select("papers", {"storage_path": f"eq.{path}", "select": "id"})
    if existing:
        client.update("papers", {"id": f"eq.{existing[0]['id']}"}, {"size_bytes": len(pdf)})
        paper_row = existing[0]["id"]
    else:
        client.insert("papers", [{"kind": db_kind, "medium": medium, "year": year, "storage_path": path,
                                  "size_bytes": len(pdf), "attribution": ATTRIBUTION}])
        paper_row = client.select("papers", {"storage_path": f"eq.{path}", "select": "id"})[0]["id"]
    column = "paper2_pdf" if kind == "paper2" else "marking_scheme_pdf"
    client.update("past_papers", {"id": f"eq.{paper_id}"}, {column: paper_row})


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Past papers: validate, import, upload PDFs, report.")
    ap.add_argument("command", choices=["validate", "import", "upload-pdf", "report"])
    ap.add_argument("--root", default=None)
    ap.add_argument("--publish", action="store_true")
    ap.add_argument("--paper")
    ap.add_argument("--kind", choices=["paper2", "marking_scheme"])
    ap.add_argument("--pdf", type=Path)
    args = ap.parse_args(argv)

    root = Path(args.root or "../../content")
    papers, errors = validate_all(root)
    if args.command in ("validate", "import", "report"):
        for e in errors:
            print("  - " + e)
        if errors:
            print(f"{len(errors)} problem(s); nothing imported")
            return 1
    if args.command == "validate":
        print(f"{len(papers)} past paper(s) valid")
        return 0
    if args.command == "report":
        for chapter, n in sorted(chapter_report(papers).items()):
            print(f"{chapter}: {n}")
        return 0

    settings = load_settings()
    try:
        with SupabaseClient(settings.supabase_url, settings.supabase_service_role_key) as client:
            if args.command == "import":
                waiting = [p.paper.id for p in papers if pending_review(p)]
                if args.publish and waiting:
                    print(f"Not published: {', '.join(waiting)} still wait for a second person to check the chapter mapping "
                          "(reviewed_by). Import without --publish, or add the reviewer's name first.")
                    return 1
                known = client.content_file_hashes()
                for p in papers:
                    # Diagrams first, so a question never points at a file that is not there yet.
                    new_rows = []
                    for rel in paper_images(p):
                        data = (root / rel).read_bytes()
                        digest = hashlib.sha256(data).hexdigest()
                        if known.get(rel) != digest:
                            client.upload_image(rel, data)
                            new_rows.append({"path": rel, "sha256": digest, "size_bytes": len(data)})
                            known[rel] = digest
                    client.record_content_files(new_rows)
                    res = client.rpc("import_past_paper", {"p_payload": p.model_dump(), "p_publish": args.publish})
                    print(f"{p.paper.id}: {res['questions']} questions")
            else:
                if not (args.paper and args.kind and args.pdf):
                    print("upload-pdf needs --paper, --kind and --pdf")
                    return 2
                [row] = client.select("past_papers", {"id": f"eq.{args.paper}", "select": "year,medium"}) or [None]
                if row is None:
                    print(f"{args.paper} is not imported yet")
                    return 2
                upload_pdf(client, args.paper, args.kind, args.pdf.read_bytes(), row["year"], row["medium"])
                print(f"{args.paper} {args.kind} uploaded")
    except (SupabaseError, ValueError) as exc:
        print(f"Stopped: {exc}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
