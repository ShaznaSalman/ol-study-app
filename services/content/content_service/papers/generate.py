"""Generate printable PDFs from database content into the 'papers' bucket and the papers table.

Object key: <chapter_id>/<kind>-<medium>-v<hash8>.pdf. A paper whose input hash matches the current
row is skipped, so running twice uploads once. Never runs on a user request path.
"""

from __future__ import annotations

import hashlib
import json
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import pymupdf

from ..supabase_client import SupabaseClient
from .builders import GENERATOR_VERSION, KINDS, build_kind, meta
from .source import ChapterContent, load_chapter


@dataclass
class PaperResult:
    chapter_id: str
    kind: str
    status: str            # uploaded | skipped | empty
    storage_path: str | None = None
    pages: int | None = None
    size_bytes: int | None = None

    def line(self) -> str:
        extra = f" {self.storage_path} ({self.pages} pages, {self.size_bytes:,} bytes)" if self.status == "uploaded" else ""
        return f"{self.chapter_id} {self.kind}: {self.status}{extra}"


def _images_of(ch: ChapterContent, kind: str) -> list[str]:
    if kind in ("questions", "answers"):
        return sorted({q["image_path"] for q in ch.questions if q.get("image_path")})
    if kind == "notes" and ch.notes:
        return [i["path"] for s in ch.notes.get("sections", []) for i in s.get("images", [])]
    if kind == "activities":
        return [a["setup_image"] for a in ch.activities if a.get("setup_image")]
    return []


def input_hash(ch: ChapterContent, kind: str, image_hashes: dict[str, str]) -> str:
    """sha256 over exactly what the PDF is built from, plus image contents and the generator version."""
    part: Any = {
        "questions": ch.questions, "answers": ch.questions, "notes": ch.notes,
        "activities": ch.activities, "practical": ch.practical,
    }[kind]
    blob = {"v": GENERATOR_VERSION, "kind": kind, "medium": ch.medium, "meta": meta(ch), "summary": ch.summary,
            "content": part, "images": {p: image_hashes.get(p, "") for p in _images_of(ch, kind)}}
    return hashlib.sha256(json.dumps(blob, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


class ImageCache:
    """Downloads content images once per run into a temporary folder."""

    def __init__(self, client: SupabaseClient, folder: Path) -> None:
        self.client, self.folder = client, folder

    def __call__(self, path: str) -> str | None:
        local = self.folder / path
        if not local.exists():
            try:
                data = self.client.download("content-images", path)
            except Exception:  # noqa: BLE001 - a missing figure must not stop the whole paper
                return None
            local.parent.mkdir(parents=True, exist_ok=True)
            local.write_bytes(data)
        return str(local)


def generate(client: SupabaseClient, chapter_id: str | None = None, kinds: tuple[str, ...] = KINDS,
             medium: str = "en") -> list[PaperResult]:
    ids = [chapter_id] if chapter_id else [r["id"] for r in client.select("chapters", {"select": "id", "order": "id"})]
    image_hashes = client.content_file_hashes()
    results: list[PaperResult] = []
    with tempfile.TemporaryDirectory(prefix="ol-papers-") as tmp:
        images = ImageCache(client, Path(tmp))
        for cid in ids:
            ch = load_chapter(client, cid, medium)
            existing = {r["kind"]: r for r in client.select("papers", {
                "chapter_id": f"eq.{cid}", "medium": f"eq.{medium}", "kind": f"in.({','.join(KINDS)})",
                "select": "id,kind,storage_path,content_hash"})}
            for kind in kinds:
                digest = input_hash(ch, kind, image_hashes)
                current = existing.get(kind)
                if current and current.get("content_hash") == digest:
                    results.append(PaperResult(cid, kind, "skipped", current["storage_path"]))
                    continue
                pdf = build_kind(kind, ch, images)
                if pdf is None:
                    results.append(PaperResult(cid, kind, "empty"))
                    continue
                path = f"{cid}/{kind}-{medium}-v{digest[:8]}.pdf"
                with pymupdf.open(stream=pdf, filetype="pdf") as doc:
                    pages = doc.page_count
                client.upload("papers", path, pdf, "application/pdf")
                row = {"storage_path": path, "content_hash": digest, "size_bytes": len(pdf), "pages": pages}
                if current:
                    client.update("papers", {"id": f"eq.{current['id']}"}, row)
                    if current["storage_path"] != path:
                        client.remove("papers", [current["storage_path"]])
                else:
                    client.insert("papers", [{"chapter_id": cid, "kind": kind, "medium": medium, **row}])
                results.append(PaperResult(cid, kind, "uploaded", path, pages, len(pdf)))
    return results


def summary(results: list[PaperResult]) -> dict[str, Any]:
    counts: dict[str, int] = {}
    for r in results:
        counts[r.status] = counts.get(r.status, 0) + 1
    return {"counts": counts, "papers": [asdict(r) for r in results]}
