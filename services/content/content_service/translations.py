"""Sinhala and Tamil translations (stage 17).

Files next to each English chapter: content/SL_OL/<SUBJ>/<GRADE>/chNN.si.json and chNN.ta.json
    {"chapter_id": "...", "medium": "si", "reviewed_by": "<bilingual teacher>", "reviewed_on": "2026-11-28",
     "questions": {"<question id>": {"stem": "...", "options": [...], "explanation": "..."}},
     "notes": {"intro": "...", "sections": [{"heading": "...", "points": ["..."]}]},          (optional)
     "activities": [{"title", "aim", "materials", "steps", "observation", "conclusion"}]}   (optional)
No machine translation is shipped without a bilingual teacher's review recorded in the file.

    python -m content_service.translations export --chapter ID [--out file.xlsx]   # workbook for a teacher
    python -m content_service.translations import-workbook file.xlsx --reviewed-by NAME [--reviewed-on DATE]
    python -m content_service.translations validate
    python -m content_service.translations report          # untranslated questions per chapter
    python -m content_service.translations import          # into Supabase (service role)
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import unicodedata
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError

from .settings import load_settings
from .supabase_client import SupabaseClient, SupabaseError
from .validate import load_manifest

MEDIUMS = ("si", "ta")
SCRIPT_RANGES = {"si": (0x0D80, 0x0DFF), "ta": (0x0B80, 0x0BFF)}
MIN_SCRIPT_SHARE = 0.6          # of the letters in a text; the rest may be formulae, units, names


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class QText(_Strict):
    stem: str = Field(min_length=1)
    options: list[str] | None = None
    explanation: str | None = None


class NoteSectionT(_Strict):
    heading: str
    points: list[str] = []


class NotesT(_Strict):
    intro: str = ""
    sections: list[NoteSectionT] = []


class ActivityT(_Strict):
    title: str
    aim: str
    materials: list[str] = []
    steps: list[str] = []
    observation: str = ""
    conclusion: str = ""


class TranslationFile(_Strict):
    chapter_id: str
    medium: Literal["si", "ta"]
    reviewed_by: str = Field(min_length=2)
    reviewed_on: dt.date
    questions: dict[str, QText] = {}
    notes: NotesT | None = None
    activities: list[ActivityT] = []


def script_share(text: str, medium: str) -> float | None:
    """Share of letters in the medium's script, or None when the text has fewer than 3 letters."""
    lo, hi = SCRIPT_RANGES[medium]
    letters = [c for c in text if unicodedata.category(c)[0] in ("L", "M")]
    if len(letters) < 3:
        return None
    return sum(lo <= ord(c) <= hi for c in letters) / len(letters)


def _script_errors(where: str, text: str | None, medium: str) -> list[str]:
    if not text:
        return []
    share = script_share(text, medium)
    if share is not None and share < MIN_SCRIPT_SHARE:
        name = "Sinhala" if medium == "si" else "Tamil"
        return [f"{where}: not {name} script ({round(share * 100)}% {name} letters): wrong column?"]
    return []


def english_chapter(root: Path, chapter_id: str) -> dict:
    entry = next(c for c in load_manifest(root).chapters if c.id == chapter_id)
    return json.loads((root / entry.file).read_text(encoding="utf-8"))


def validate_translation(data: TranslationFile, english: dict) -> list[str]:
    errors: list[str] = []
    m = data.medium
    en_q = {q["id"]: q for q in english["chapter"]["questions"]}
    for qid, t in data.questions.items():
        q = en_q.get(qid)
        if q is None:
            errors.append(f"{qid}: not a question of {data.chapter_id}")
            continue
        if len(q.get("options") or []) != len(t.options or []):
            errors.append(f"{qid}: {len(t.options or [])} options, English has {len(q.get('options') or [])}")
        errors += _script_errors(f"{qid} stem", t.stem, m)
        errors += _script_errors(f"{qid} explanation", t.explanation, m)
        for i, o in enumerate(t.options or []):
            errors += _script_errors(f"{qid} option {i + 1}", o, m)
    if data.notes:
        n_en = len((english["chapter"].get("notes") or {}).get("sections", []))
        if len(data.notes.sections) > n_en:
            errors.append(f"notes: {len(data.notes.sections)} sections, English has {n_en}")
        for i, s in enumerate(data.notes.sections):
            errors += _script_errors(f"notes section {i + 1}", s.heading + " " + " ".join(s.points), m)
    return errors


def translation_files(root: Path) -> list[Path]:
    return sorted(p for m in MEDIUMS for p in (root / "SL_OL").glob(f"*/*/ch*.{m}.json"))


def load_translation(path: Path) -> tuple[TranslationFile | None, list[str]]:
    try:
        return TranslationFile.model_validate(json.loads(path.read_text(encoding="utf-8"))), []
    except json.JSONDecodeError as exc:
        return None, [f"{path.name}: not valid JSON ({exc})"]
    except ValidationError as exc:
        return None, [f"{path.name}: {'.'.join(str(p) for p in e['loc'])}: {e['msg']}" for e in exc.errors()]


def validate_all(root: Path) -> tuple[list[TranslationFile], list[str]]:
    out, errors = [], []
    for path in translation_files(root):
        data, errs = load_translation(path)
        if data:
            errs += [f"{path.name}: {e}" for e in validate_translation(data, english_chapter(root, data.chapter_id))]
        errors += errs
        if data and not errs:
            out.append(data)
    return out, errors


def untranslated(root: Path) -> dict[tuple[str, str], int]:
    """(chapter, medium) -> questions without a translation (chapters with a translation file)."""
    report = {}
    for t in validate_all(root)[0]:
        en = english_chapter(root, t.chapter_id)
        report[(t.chapter_id, t.medium)] = sum(1 for q in en["chapter"]["questions"] if q["id"] not in t.questions)
    return report


# ---- workbook ------------------------------------------------------------------------------
QCOLS = ["id", "en_stem", "en_options", "en_explanation", "si_stem", "si_options", "si_explanation",
         "ta_stem", "ta_options", "ta_explanation"]
SEP = " | "


def export_workbook(root: Path, chapter_id: str, out: Path) -> None:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font

    en = english_chapter(root, chapter_id)
    rel = next(c.file for c in load_manifest(root).chapters if c.id == chapter_id)
    existing = {}
    for m in MEDIUMS:
        p = (root / rel).with_suffix(f".{m}.json")
        if p.exists():
            existing[m] = json.loads(p.read_text(encoding="utf-8"))
    wb = Workbook()
    ws = wb.active
    ws.title = "questions"
    ws.append(QCOLS)
    for q in en["chapter"]["questions"]:
        key = en["answer_keys"].get(q["id"], {})
        row = [q["id"], q["stem"], SEP.join(q.get("options") or []), key.get("explanation") or ""]
        for m in MEDIUMS:
            t = existing.get(m, {}).get("questions", {}).get(q["id"], {})
            row += [t.get("stem", ""), SEP.join(t.get("options") or []), t.get("explanation") or ""]
        ws.append(row)
    ns = wb.create_sheet("notes")
    ns.append(["section", "en_heading", "en_points", "si_heading", "si_points", "ta_heading", "ta_points"])
    for i, s in enumerate((en["chapter"].get("notes") or {}).get("sections", []), 1):
        row = [i, s["heading"], "\n".join(s.get("points", []))]
        for m in MEDIUMS:
            ts = (existing.get(m, {}).get("notes") or {}).get("sections", [])
            row += [ts[i - 1]["heading"], "\n".join(ts[i - 1]["points"])] if i <= len(ts) else ["", ""]
        ns.append(row)
    for sheet in (ws, ns):
        for cell in sheet[1]:
            cell.font = Font(bold=True)
        for col in sheet.columns:
            sheet.column_dimensions[col[0].column_letter].width = 40
            for c in col:
                c.alignment = Alignment(wrap_text=True, vertical="top")
        sheet.freeze_panes = "B2"
    meta = wb.create_sheet("about")
    meta.append(["chapter_id", chapter_id])
    meta.append(["how", "Fill the si_ / ta_ columns. Options are separated by ' | ' and must have the same count as English."])
    wb.save(out)


def import_workbook(root: Path, path: Path, reviewed_by: str, reviewed_on: dt.date) -> tuple[list[Path], list[str]]:
    from openpyxl import load_workbook

    wb = load_workbook(path, read_only=True)
    chapter_id = next(r[1] for r in wb["about"].iter_rows(values_only=True) if r[0] == "chapter_id")
    rel = next(c.file for c in load_manifest(root).chapters if c.id == chapter_id)
    rows = list(wb["questions"].iter_rows(values_only=True))
    head = list(rows[0])
    note_rows = list(wb["notes"].iter_rows(values_only=True))[1:] if "notes" in wb.sheetnames else []
    written, errors = [], []
    for m in MEDIUMS:
        qs = {}
        for r in rows[1:]:
            v = dict(zip(head, r, strict=False))
            if v.get(f"{m}_stem"):
                opts = [o.strip() for o in str(v.get(f"{m}_options") or "").split("|")] if v.get(f"{m}_options") else None
                qs[v["id"]] = {"stem": str(v[f"{m}_stem"]).strip(), "options": opts,
                               "explanation": (str(v[f"{m}_explanation"]).strip() or None) if v.get(f"{m}_explanation") else None}
        col = 3 if m == "si" else 5
        sections = [{"heading": str(r[col]).strip(), "points": [p.strip() for p in str(r[col + 1] or "").splitlines() if p.strip()]}
                    for r in note_rows if r[col]]
        if not qs and not sections:
            continue
        payload = {"chapter_id": chapter_id, "medium": m, "reviewed_by": reviewed_by, "reviewed_on": reviewed_on.isoformat(),
                   "questions": qs, **({"notes": {"intro": "", "sections": sections}} if sections else {})}
        data = TranslationFile.model_validate(payload)
        errs = validate_translation(data, english_chapter(root, chapter_id))
        if errs:
            errors += [f"{m}: {e}" for e in errs]
            continue
        out = (root / rel).with_suffix(f".{m}.json")
        out.write_text(json.dumps(data.model_dump(mode="json", exclude_none=True), ensure_ascii=False, indent=1), encoding="utf-8")
        written.append(out)
    return written, errors


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Sinhala and Tamil translations.")
    ap.add_argument("command", choices=["export", "import-workbook", "validate", "report", "import"])
    ap.add_argument("workbook", nargs="?", type=Path)
    ap.add_argument("--root", default="../../content")
    ap.add_argument("--chapter")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--reviewed-by")
    ap.add_argument("--reviewed-on", default=dt.date.today().isoformat())
    args = ap.parse_args(argv)
    root = Path(args.root)

    if args.command == "export":
        out = args.out or Path(f"{args.chapter}.translation.xlsx")
        export_workbook(root, args.chapter, out)
        print(f"wrote {out}")
        return 0
    if args.command == "import-workbook":
        if not args.workbook or not args.reviewed_by:
            print("import-workbook needs the .xlsx file and --reviewed-by (the bilingual teacher who checked it)")
            return 2
        written, errors = import_workbook(root, args.workbook, args.reviewed_by, dt.date.fromisoformat(args.reviewed_on))
        for e in errors:
            print("  - " + e)
        for w in written:
            print(f"wrote {w}")
        return 1 if errors else 0

    files, errors = validate_all(root)
    for e in errors:
        print("  - " + e)
    if errors:
        return 1
    if args.command == "validate":
        print(f"{len(files)} translation file(s) valid")
        return 0
    if args.command == "report":
        for (ch, m), n in sorted(untranslated(root).items()):
            print(f"{ch} {m}: {n} untranslated")
        return 0
    settings = load_settings()
    try:
        with SupabaseClient(settings.supabase_url, settings.supabase_service_role_key) as client:
            for t in files:
                res = client.rpc("import_translation", {"p_payload": t.model_dump(mode="json", exclude_none=True)})
                print(f"{t.chapter_id} {t.medium}: {res['translated']}/{res['total']}{' complete' if res['complete'] else ''}")
                if res["complete"]:
                    # printable papers in this medium (Noto Sans Sinhala / Tamil embedded, shaped)
                    from .papers.generate import generate
                    for r in generate(client, t.chapter_id, medium=t.medium):
                        if r.status == "uploaded":
                            print(f"  {r.line()}")
    except SupabaseError as exc:
        print(f"Stopped: {exc}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
