"""Stage 13: past paper validation and the chapter report."""

from __future__ import annotations

import json
from pathlib import Path

from content_service.past_papers import chapter_report, paper_images, pending_review, validate_all, validate_paper
from tests.conftest import make_chapter, write_tree

CH = "SL_OL.SCI.G10.C09"


def paper(n: int = 40, chapter: str | None = CH) -> dict:
    pid = "SL_OL.SCI.PP2022.EN"
    qs = [{"id": f"{pid}.Q{i:02d}", "stem": f"Official question {i}?", "options": ["1", "2", "3", "4"],
           **({"chapter_id": chapter} if chapter is not None else {})} for i in range(1, n + 1)]
    return {"paper": {"id": pid, "subject": "SL_OL.SCI", "year": 2022, "medium": "en", "duration_min": 60},
            "reviewed_by": "A. Perera (checked by B. Silva)", "questions": qs,
            "answer_keys": {q["id"]: {"correct_index": 1} for q in qs}}


def write(root: Path, data: dict) -> Path:
    f = root / "SL_OL" / "past_papers" / "SCI" / "2022-en-paper1.json"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(data), encoding="utf-8")
    return f


def test_a_valid_paper_passes_and_reports_chapters(tmp_path: Path):
    write_tree(tmp_path, [make_chapter()])
    write(tmp_path, paper())
    papers, errors = validate_all(tmp_path)
    assert errors == [] and len(papers) == 1
    assert chapter_report(papers) == {CH: 40}


def test_39_questions_is_rejected(tmp_path: Path):
    _, errors = validate_paper(write(tmp_path, paper(39)), {CH})
    assert any("exactly 40 questions, found 39" in e for e in errors)


def test_a_question_without_chapter_is_rejected(tmp_path: Path):
    data = paper()
    del data["questions"][5]["chapter_id"]
    _, errors = validate_paper(write(tmp_path, data), {CH})
    assert errors and "chapter_id" in errors[0]


def test_unknown_chapter_and_order_are_checked(tmp_path: Path):
    data = paper()
    data["questions"][0]["chapter_id"] = "SL_OL.SCI.G10.C99"
    data["questions"][1]["id"], data["questions"][2]["id"] = data["questions"][2]["id"], data["questions"][1]["id"]
    _, errors = validate_paper(write(tmp_path, data), {CH})
    assert any("unknown chapter_id" in e for e in errors)
    assert any("official order" in e for e in errors)


def test_a_diagram_must_exist_and_is_listed_for_upload(tmp_path: Path):
    data = paper()
    data["questions"][2]["image"] = "images/SCI/past/PP2022/q03.png"
    _, errors = validate_paper(write(tmp_path, data), {CH})
    assert any("q03.png not found" in e for e in errors)
    img = tmp_path / "images" / "SCI" / "past" / "PP2022" / "q03.png"
    img.parent.mkdir(parents=True)
    img.write_bytes(b"\x89PNG")
    parsed, errors = validate_paper(write(tmp_path, data), {CH})
    assert errors == [] and parsed is not None
    assert paper_images(parsed) == ["images/SCI/past/PP2022/q03.png"]


def test_a_paper_waiting_for_its_second_check_is_marked_pending(tmp_path: Path):
    data = paper()
    data["reviewed_by"] = "PENDING: a second person must check the chapter mapping"
    parsed, errors = validate_paper(write(tmp_path, data), {CH})
    assert errors == [] and parsed is not None and pending_review(parsed)
    parsed, _ = validate_paper(write(tmp_path, paper()), {CH})
    assert parsed is not None and not pending_review(parsed)


def test_the_real_papers_in_content_are_valid():
    papers, errors = validate_all(Path(__file__).resolve().parents[3] / "content")
    assert errors == []
    assert all(len(p.questions) == 40 for p in papers)
