"""Shared fixtures: a tiny valid content tree, and a fake Supabase that behaves like import_chapter."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

import httpx
import pytest

os.environ.setdefault("SUPABASE_URL", "http://localhost:54321")
os.environ.setdefault("SUPABASE_SERVICE_ROLE_KEY", "test-service-role-key")
os.environ.setdefault("ADMIN_API_TOKEN", "test-admin-token-at-least-24-chars")
os.environ.setdefault("VERIFY_UPLOADS_INTERVAL", "0")

REPO_CONTENT = Path(__file__).resolve().parents[3] / "content"
PNG = bytes.fromhex("89504e470d0a1a0a0000000d4948445200000001000000010806000000"
                    "1f15c4890000000d49444154789c6360000002000154a24f5d0000000049454e44ae426082")


def make_chapter(n_mcq: int = 100, chapter_id: str = "SL_OL.SCI.G10.C09", with_image: bool = True) -> dict:
    questions, keys = [], {}
    for i in range(1, n_mcq + 1):
        qid = f"{chapter_id}.Q{i:03d}"
        questions.append({"id": qid, "kind": "mcq", "topic": "Forces" if i <= 50 else "Moments", "difficulty": 1,
                          "stem": f"Question number {i}?", "options": ["A", "B", "C", "D"], "image": None})
        keys[qid] = {"correct_index": i % 4, "explanation": None}
    wid = f"{chapter_id}.W001"
    questions.append({"id": wid, "kind": "one_word", "topic": None, "difficulty": 1, "stem": "Unit of force?",
                      "options": None, "image": "images/SCI/G10/ch09/force.png" if with_image else None})
    keys[wid] = {"correct_text": "newton"}
    _, subj, grade, c = chapter_id.split(".")
    return {"chapter": {"id": chapter_id, "curriculum": "SL_OL", "subject": subj, "grade": grade, "part": "I",
                        "number": int(c[1:]), "title": "Test Chapter", "strands": "Physics", "medium": "en",
                        "syllabus_version": "2015", "summary": "A test.", "questions": questions,
                        "notes": {"intro": "Intro", "sections": [{"heading": "H", "points": ["p"], "equations": [],
                                                                  "images": []}]},
                        "activities": [], "practical": None},
            "answer_keys": keys}


def write_tree(root: Path, chapters: list[dict]) -> Path:
    entries = []
    for data in chapters:
        ch = data["chapter"]
        rel = f"SL_OL/{ch['subject']}/{ch['grade']}/ch{ch['number']:02d}.json"
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(json.dumps(data), encoding="utf-8")
        counts = {k: sum(1 for q in ch["questions"] if q["kind"] == k) for k in ("mcq", "one_word", "structured", "diagram")}
        counts.update(activities=0, notes_sections=1, practical_sections=0)
        entries.append({"id": ch["id"], "subject": ch["subject"], "grade": ch["grade"], "part": ch["part"],
                        "number": ch["number"], "title": ch["title"], "file": rel, "counts": counts})
        for q in ch["questions"]:
            if q["image"]:
                (root / q["image"]).parent.mkdir(parents=True, exist_ok=True)
                (root / q["image"]).write_bytes(PNG)
    (root / "manifest.json").write_text(json.dumps({"curriculum": "SL_OL", "medium": "en", "chapters": entries}),
                                        encoding="utf-8")
    return root


@pytest.fixture
def content_root(tmp_path: Path) -> Path:
    return write_tree(tmp_path, [make_chapter()])


class FakeSupabase:
    """Records calls and imitates import_chapter's hash shortcut and Storage uploads."""

    def __init__(self) -> None:
        self.hashes: dict[str, str] = {}
        self.files: dict[str, str] = {}
        self.uploads: list[str] = []
        self.rpc_calls: list[dict] = []
        self.auth_headers: set[str] = set()

    def handler(self, request: httpx.Request) -> httpx.Response:
        self.auth_headers.add(request.headers.get("apikey", ""))
        path = request.url.path
        if path == "/rest/v1/rpc/import_chapter":
            body = json.loads(request.content)
            self.rpc_calls.append(body)
            cid = body["p_payload"]["chapter"]["id"]
            digest = hashlib.md5(json.dumps(body["p_payload"], sort_keys=True).encode()).hexdigest()
            changed = self.hashes.get(cid) != digest
            if changed and not body["p_dry_run"]:
                self.hashes[cid] = digest
            n = len(body["p_payload"]["chapter"]["questions"]) if changed else 0
            return httpx.Response(200, json={"chapter_id": cid, "changed": changed, "changes": n,
                                             "dry_run": body["p_dry_run"], "tables": {"questions": n}})
        if path == "/rest/v1/content_files" and request.method == "GET":
            return httpx.Response(200, json=[{"path": p, "sha256": h} for p, h in self.files.items()])
        if path == "/rest/v1/content_files" and request.method == "POST":
            for row in json.loads(request.content):
                self.files[row["path"]] = row["sha256"]
            return httpx.Response(201)
        if path.startswith("/storage/v1/object/content-images/"):
            self.uploads.append(path.removeprefix("/storage/v1/object/content-images/"))
            return httpx.Response(200, json={"Key": path})
        return httpx.Response(404, json={"message": "not found"})


@pytest.fixture
def fake_supabase() -> FakeSupabase:
    return FakeSupabase()


@pytest.fixture
def client(fake_supabase: FakeSupabase):
    from content_service.supabase_client import SupabaseClient

    c = SupabaseClient("http://supabase.test", "service-key", transport=httpx.MockTransport(fake_supabase.handler))
    yield c
    c.close()
