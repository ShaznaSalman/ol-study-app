"""A fake Supabase (PostgREST + Storage) holding imported chapters, for the stage 9 tests.

It answers exactly the requests the service makes, shaped like PostgREST's responses (embedded
resources, eq./in./is. filters), so the generator reads 'database content', not chapter files.
"""

from __future__ import annotations

import json
import uuid
from pathlib import Path
from typing import Any

import httpx

REPO = Path(__file__).resolve().parents[3]
SUBJECTS = {"SCI": "Science", "ICT": "ICT"}


def _match(row: dict[str, Any], params: dict[str, str]) -> bool:
    for key, cond in params.items():
        if key in ("select", "order", "limit", "on_conflict"):
            continue
        op, _, val = cond.partition(".")
        have = row.get(key)
        if op == "eq" and str(have) != val:
            return False
        if op == "in" and str(have) not in val.strip("()").split(","):
            return False
        if op == "is" and have is not (val == "true"):
            return False
    return True


class FakeDB:
    def __init__(self) -> None:
        self.chapters: dict[str, dict[str, Any]] = {}
        self.questions: list[dict[str, Any]] = []
        self.content: dict[str, dict[str, Any]] = {}       # chapter_id -> notes/practical/activities
        self.papers: list[dict[str, Any]] = []
        self.objects: dict[tuple[str, str], bytes] = {}
        self.uploads: list[tuple[str, str]] = []
        self.profiles: dict[str, dict[str, Any]] = {}
        self.answered: dict[tuple[str, str], int] = {}       # (user, chapter) -> distinct questions answered
        self.classes: dict[str, dict[str, Any]] = {}          # class id -> {teacher, code, members}

    # ---- seeding ------------------------------------------------------------------------------
    def load_chapter_file(self, rel: str, published: bool = True) -> str:
        data = json.loads((REPO / "content" / rel).read_text(encoding="utf-8"))
        ch, keys = data["chapter"], data["answer_keys"]
        grade_label = f"Grade {ch['grade'][1:]}"
        self.chapters[ch["id"]] = {
            "id": ch["id"], "number": ch["number"], "title": ch["title"], "part": ch.get("part"),
            "strands": ch.get("strands"), "summary": ch.get("summary"), "published": published,
            "grade": {"label": grade_label, "subject": {"code": ch["subject"], "name": SUBJECTS[ch["subject"]]}}}
        for q in ch["questions"]:
            k = keys.get(q["id"], {})
            self.questions.append({
                "id": q["id"], "chapter_id": ch["id"], "kind": q["kind"], "active": True,
                "image_path": q.get("image"), "image_caption": q.get("image_caption"),
                "topic": {"title": q["topic"]} if q.get("topic") else None,
                "texts": [{"medium": "en", "stem": q["stem"], "options": q.get("options"), "explanation": k.get("explanation")}],
                "key": {"correct_index": k.get("correct_index"), "correct_text": k.get("correct_text")}})
        self.content[ch["id"]] = {"notes": ch.get("notes"), "practical": ch.get("practical"),
                                  "activities": ch.get("activities") or []}
        for rel_img in {q["image"] for q in ch["questions"] if q.get("image")} | {
                i["path"] for s in (ch.get("notes") or {}).get("sections", []) for i in s.get("images", [])} | {
                a["setup_image"] for a in ch.get("activities") or [] if a.get("setup_image")}:
            path = REPO / "content" / rel_img
            if path.exists():
                self.objects[("content-images", rel_img)] = path.read_bytes()
        return ch["id"]

    def add_user(self, user_id: str, handle: str, role: str = "student") -> None:
        self.profiles[user_id] = {"handle": handle, "role": role}

    # ---- transport ----------------------------------------------------------------------------
    def transport(self) -> httpx.MockTransport:
        return httpx.MockTransport(self.handler)

    def handler(self, req: httpx.Request) -> httpx.Response:
        path, params = req.url.path, dict(req.url.params)
        if path.startswith("/storage/v1/object/"):
            return self._storage(req, path.removeprefix("/storage/v1/object/"))
        table = path.removeprefix("/rest/v1/")
        if table == "rpc/class_set_info":
            body = json.loads(req.content)
            cls = self.classes.get(body["p_class_id"])
            ok = cls and (cls["teacher"] == body["p_user_id"] or self.profiles.get(body["p_user_id"], {}).get("role") == "admin")
            return httpx.Response(200, content=json.dumps({"code": cls["code"], "members": cls["members"]} if ok else None))
        if table == "rpc/paper_access":
            return httpx.Response(200, json=self._paper_access(**json.loads(req.content)))
        if table == "content_files":
            return httpx.Response(200, json=[])
        if req.method == "GET":
            return httpx.Response(200, json=self._select(table, params))
        if table == "papers" and req.method == "POST":
            for row in json.loads(req.content):
                self.papers.append({"id": str(uuid.uuid4()), **row})
            return httpx.Response(201)
        if table == "papers" and req.method == "PATCH":
            for row in self.papers:
                if _match(row, params):
                    row.update(json.loads(req.content))
            return httpx.Response(204)
        return httpx.Response(404, json={"message": f"fake: no route {req.method} {path}"})

    def _select(self, table: str, params: dict[str, str]) -> list[dict[str, Any]]:
        if table == "chapters":
            rows = [c for c in self.chapters.values() if _match(c, params)]
            return sorted(rows, key=lambda c: c["id"])
        if table == "questions":
            return sorted((q for q in self.questions if _match(q, params)), key=lambda q: q["id"])
        if table in ("notes", "practicals"):
            key = "notes" if table == "notes" else "practical"
            cid = params["chapter_id"].removeprefix("eq.")
            item = self.content.get(cid, {}).get(key)
            return [{"medium": "en", **item}] if item else []
        if table == "activities":
            cid = params["chapter_id"].removeprefix("eq.")
            return [{"medium": "en", "position": i, **a} for i, a in enumerate(self.content.get(cid, {}).get("activities", []), 1)]
        if table == "papers":
            return [dict(p) for p in self.papers if _match(p, params)]
        return []

    def _storage(self, req: httpx.Request, rest: str) -> httpx.Response:
        bucket, _, name = rest.partition("/")
        if req.method == "POST":
            self.objects[(bucket, name)] = req.content
            self.uploads.append((bucket, name))
            return httpx.Response(200, json={"Key": rest})
        if req.method == "DELETE":
            for p in json.loads(req.content)["prefixes"]:
                self.objects.pop((bucket, p), None)
            return httpx.Response(200, json=[])
        data = self.objects.get((bucket, name))
        return httpx.Response(200, content=data) if data is not None else httpx.Response(404, json={"message": "Object not found"})

    def _paper_access(self, p_user_id: str, p_paper_id: str) -> dict[str, Any] | None:
        paper = next((p for p in self.papers if p["id"] == p_paper_id), None)
        if paper is None:
            return None
        prof = self.profiles.get(p_user_id, {})
        ch = self.chapters.get(paper["chapter_id"], {})
        return {"paper_id": paper["id"], "kind": paper["kind"], "medium": paper["medium"],
                "storage_path": paper["storage_path"], "chapter_id": paper["chapter_id"],
                "published": ch.get("published", False), "role": prof.get("role"), "handle": prof.get("handle"),
                "answered": self.answered.get((p_user_id, paper["chapter_id"]), 0)}
