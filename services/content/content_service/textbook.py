"""Admin command: split a government textbook PDF into chapter extracts for the 'textbooks' bucket.

    python -m content_service.textbook --pdf "Grade 10 Science Part I.pdf" --map g10-sci-1.json

The map gives each chapter's page range in the PDF (1-based, inclusive):
    {"SL_OL.SCI.G10.C01": [9, 24], "SL_OL.SCI.G10.C02": [25, 40]}
Each extract is uploaded to textbooks/<chapter_id>.pdf and recorded in public.textbooks.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import pymupdf

from .settings import load_settings
from .supabase_client import SupabaseClient, SupabaseError

CHAPTER_RE = re.compile(r"^[A-Z_]+\.[A-Z]+\.G\d+\.C\d{2}$")


def parse_map(raw: dict[str, object], page_count: int) -> dict[str, tuple[int, int]]:
    """Validates the chapter map; raises ValueError naming every problem."""
    problems, out = [], {}
    for cid, rng in raw.items():
        if not CHAPTER_RE.match(cid):
            problems.append(f"{cid}: not a chapter id")
            continue
        if not (isinstance(rng, list) and len(rng) == 2 and all(isinstance(n, int) for n in rng)):
            problems.append(f"{cid}: range must be [first, last]")
            continue
        first, last = rng
        if not 1 <= first <= last <= page_count:
            problems.append(f"{cid}: pages {first}-{last} outside 1-{page_count}")
            continue
        out[cid] = (first, last)
    if problems:
        raise ValueError("; ".join(problems))
    return out


def split(pdf: bytes, ranges: dict[str, tuple[int, int]]) -> dict[str, bytes]:
    parts = {}
    with pymupdf.open(stream=pdf, filetype="pdf") as src:
        for cid, (first, last) in ranges.items():
            with pymupdf.open() as out:
                out.insert_pdf(src, from_page=first - 1, to_page=last - 1)
                out.set_metadata({"title": f"{cid} (Educational Publications Department textbook extract)"})
                parts[cid] = out.tobytes(garbage=3, deflate=True)
    return parts


def upload(client: SupabaseClient, parts: dict[str, bytes], ranges: dict[str, tuple[int, int]], source: str) -> None:
    rows = []
    for cid, data in parts.items():
        path = f"{cid}.pdf"
        client.upload("textbooks", path, data, "application/pdf")
        first, last = ranges[cid]
        rows.append({"chapter_id": cid, "storage_path": path, "first_page": first, "last_page": last,
                     "size_bytes": len(data), "source": source})
    client.upsert("textbooks", rows, on_conflict="chapter_id")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Split a textbook PDF into chapter extracts.")
    ap.add_argument("--pdf", required=True, type=Path)
    ap.add_argument("--map", required=True, type=Path, help="JSON {chapter_id: [first_page, last_page]}")
    ap.add_argument("--dry-run", action="store_true", help="split and report sizes, upload nothing")
    args = ap.parse_args(argv)

    pdf = args.pdf.read_bytes()
    with pymupdf.open(stream=pdf, filetype="pdf") as doc:
        pages = doc.page_count
    try:
        ranges = parse_map(json.loads(args.map.read_text(encoding="utf-8")), pages)
    except ValueError as exc:
        print(f"Map problems: {exc}")
        return 1
    parts = split(pdf, ranges)
    for cid, data in parts.items():
        first, last = ranges[cid]
        print(f"{cid}: pages {first}-{last}, {len(data):,} bytes")
    if args.dry_run:
        return 0
    settings = load_settings()
    try:
        with SupabaseClient(settings.supabase_url, settings.supabase_service_role_key) as client:
            upload(client, parts, ranges, args.pdf.name)
    except SupabaseError as exc:
        print(f"Upload stopped: {exc}")
        return 2
    print(f"{len(parts)} chapter extract(s) uploaded")
    return 0


if __name__ == "__main__":
    sys.exit(main())
