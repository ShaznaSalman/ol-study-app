"""Import content/ into Supabase: validate, upload changed images, upsert each chapter.

The database work for one chapter happens inside public.import_chapter, so each chapter is one
transaction and an unchanged chapter is skipped by its content hash. Summaries contain counts only,
never answers.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .supabase_client import SupabaseClient
from .validate import images_of, validate_tree


class ValidationFailed(Exception):
    def __init__(self, errors: list[str]) -> None:
        super().__init__(f"{len(errors)} validation error(s)")
        self.errors = errors


@dataclass
class ChapterResult:
    chapter_id: str
    changed: bool
    changes: int
    tables: dict[str, int] = field(default_factory=dict)
    images_uploaded: int = 0

    def line(self) -> str:
        if not self.changed and not self.images_uploaded:
            return f"{self.chapter_id}: unchanged"
        detail = ", ".join(f"{k} {v}" for k, v in sorted(self.tables.items()) if v)
        imgs = f"; images {self.images_uploaded}" if self.images_uploaded else ""
        return f"{self.chapter_id}: {self.changes} row change(s) ({detail}){imgs}"


@dataclass
class ImportReport:
    dry_run: bool
    publish: bool
    chapters: list[ChapterResult]

    @property
    def total_changes(self) -> int:
        return sum(c.changes for c in self.chapters)

    def as_dict(self) -> dict[str, Any]:
        return {"dry_run": self.dry_run, "publish": self.publish, "total_changes": self.total_changes,
                "chapters": [c.__dict__ for c in self.chapters]}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def run_import(client: SupabaseClient, root: Path, chapter_id: str | None = None,
               dry_run: bool = False, publish: bool = False) -> ImportReport:
    reports = validate_tree(root, chapter_id)
    errors = [e for r in reports for e in r.errors]
    if errors:
        raise ValidationFailed(errors)

    known = client.content_file_hashes()
    results: list[ChapterResult] = []
    for rep in reports:
        assert rep.data is not None
        # Images first, so a chapter never points at a file that is not there yet.
        uploaded, new_rows = 0, []
        for rel in images_of(rep.data):
            data = (root / rel).read_bytes()
            digest = sha256(data)
            if known.get(rel) == digest:
                continue
            if not dry_run:
                client.upload_image(rel, data)
                new_rows.append({"path": rel, "sha256": digest, "size_bytes": len(data)})
                known[rel] = digest
            uploaded += 1
        if not dry_run:
            client.record_content_files(new_rows)

        payload = json.loads((root / rep.file).read_text(encoding="utf-8"))
        out = client.import_chapter(payload, publish=publish, dry_run=dry_run)
        results.append(ChapterResult(chapter_id=out["chapter_id"], changed=bool(out["changed"]),
                                     changes=int(out["changes"]), tables=dict(out.get("tables") or {}),
                                     images_uploaded=uploaded))
    return ImportReport(dry_run=dry_run, publish=publish, chapters=results)
