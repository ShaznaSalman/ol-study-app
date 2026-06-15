"""Reads one chapter's content (with answers) from the database through the service-role REST API."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..supabase_client import SupabaseClient


@dataclass
class ChapterContent:
    id: str
    subject_code: str
    subject_name: str
    grade_label: str
    part: str | None
    number: int
    title: str
    strands: str | None
    summary: str | None
    medium: str
    published: bool
    questions: list[dict[str, Any]] = field(default_factory=list)
    notes: dict[str, Any] | None = None
    activities: list[dict[str, Any]] = field(default_factory=list)
    practical: dict[str, Any] | None = None


def load_chapter(client: SupabaseClient, chapter_id: str, medium: str = "en") -> ChapterContent:
    ch = client.select_one("chapters", {"id": f"eq.{chapter_id}",
                                        "select": "id,number,title,part,strands,summary,published,"
                                                  "grade:grades(label,subject:subjects(code,name))"})
    if ch is None:
        raise LookupError(f"chapter {chapter_id} not found")
    questions = client.select("questions", {
        "chapter_id": f"eq.{chapter_id}", "active": "is.true",
        "select": "id,kind,image_path,image_caption,topic:topics(title),"
                  "texts:question_texts(medium,stem,options,explanation),key:answer_keys(correct_index,correct_text)",
        "order": "id"})
    rows = []
    for q in questions:
        texts = {t["medium"]: t for t in q.get("texts") or []}
        text = texts.get(medium) or texts.get("en")
        if not text:
            continue
        key = q.get("key") or {}
        if isinstance(key, list):
            key = key[0] if key else {}
        rows.append({"id": q["id"], "kind": q["kind"], "topic": (q.get("topic") or {}).get("title"),
                     "stem": text["stem"], "options": text.get("options"), "explanation": text.get("explanation"),
                     "image_path": q.get("image_path"), "image_caption": q.get("image_caption"),
                     "correct_index": key.get("correct_index"), "correct_text": key.get("correct_text")})

    def pick(table: str, select: str, order: str | None = None) -> list[dict[str, Any]]:
        params = {"chapter_id": f"eq.{chapter_id}", "medium": f"in.({medium},en)", "select": "medium," + select}
        if order:
            params["order"] = order
        got = client.select(table, params)
        mine = [r for r in got if r["medium"] == medium]
        return mine or [r for r in got if r["medium"] == "en"]

    notes = pick("notes", "intro,sections")
    practical = pick("practicals", "intro,sections")
    activities = pick("activities", "position,title,aim,materials,steps,observation,conclusion,setup_image", "position")
    grade = ch["grade"]
    return ChapterContent(
        id=ch["id"], subject_code=grade["subject"]["code"], subject_name=grade["subject"]["name"],
        grade_label=grade["label"], part=ch.get("part"), number=ch["number"], title=ch["title"],
        strands=ch.get("strands"), summary=ch.get("summary"), medium=medium, published=ch["published"],
        questions=rows, notes=notes[0] if notes else None, activities=activities,
        practical=practical[0] if practical else None)
