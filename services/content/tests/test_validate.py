from __future__ import annotations

import json
from pathlib import Path

import pytest

from content_service.validate import main as validate_main
from content_service.validate import validate_tree
from tests.conftest import REPO_CONTENT, make_chapter, write_tree


def errors_for(tmp_path: Path, data: dict) -> list[str]:
    write_tree(tmp_path, [data])
    return [e for r in validate_tree(tmp_path) for e in r.errors]


def test_valid_chapter_passes(content_root: Path):
    reports = validate_tree(content_root)
    assert [r.ok for r in reports] == [True]


def test_99_mcqs_fails_naming_chapter_and_count(tmp_path: Path):
    errs = errors_for(tmp_path, make_chapter(n_mcq=99))
    assert any("SL_OL.SCI.G10.C09" in e and "99 MCQs" in e for e in errs), errs


def test_duplicate_stem_differing_only_in_case_fails(tmp_path: Path):
    data = make_chapter()
    data["chapter"]["questions"][1]["stem"] = "QUESTION   number 1?"
    errs = errors_for(tmp_path, data)
    assert any("duplicate stem" in e and "Q001" in e for e in errs), errs


def test_answer_index_outside_options_fails(tmp_path: Path):
    data = make_chapter()
    data["answer_keys"]["SL_OL.SCI.G10.C09.Q005"]["correct_index"] = 4
    errs = errors_for(tmp_path, data)
    assert any("Q005 answer index 4 is outside" in e for e in errs), errs


def test_option_count_not_4_fails(tmp_path: Path):
    data = make_chapter()
    data["chapter"]["questions"][0]["options"] = ["A", "B", "C"]
    assert any("exactly 4 options" in e for e in errors_for(tmp_path, data))


def test_missing_image_fails(tmp_path: Path):
    data = make_chapter()
    write_tree(tmp_path, [data])
    (tmp_path / "images/SCI/G10/ch09/force.png").unlink()
    errs = [e for r in validate_tree(tmp_path) for e in r.errors]
    assert any("force.png is missing" in e for e in errs), errs


def test_empty_stem_fails(tmp_path: Path):
    data = make_chapter()
    data["chapter"]["questions"][3]["stem"] = "   "
    assert any("empty stem" in e for e in errors_for(tmp_path, data))


def test_question_id_from_another_chapter_fails(tmp_path: Path):
    data = make_chapter()
    data["chapter"]["questions"][0]["id"] = "SL_OL.SCI.G10.C08.Q001"
    data["answer_keys"]["SL_OL.SCI.G10.C08.Q001"] = data["answer_keys"].pop("SL_OL.SCI.G10.C09.Q001")
    assert any("does not belong to this chapter" in e for e in errors_for(tmp_path, data))


def test_question_without_key_and_key_without_question_fail(tmp_path: Path):
    data = make_chapter()
    data["answer_keys"]["SL_OL.SCI.G10.C09.Q999"] = data["answer_keys"].pop("SL_OL.SCI.G10.C09.Q010")
    errs = errors_for(tmp_path, data)
    assert any("Q010 has no answer key" in e for e in errs)
    assert any("answer key SL_OL.SCI.G10.C09.Q999 has no question" in e for e in errs)


def test_unknown_field_is_rejected(tmp_path: Path):
    data = make_chapter()
    data["chapter"]["questions"][0]["answer"] = 2  # answers must never live inside questions
    assert any("does not match the content format" in e for e in errors_for(tmp_path, data))


def test_cli_exit_code(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    write_tree(tmp_path, [make_chapter(n_mcq=99)])
    assert validate_main(["--root", str(tmp_path)]) == 1
    assert "FAIL SL_OL.SCI.G10.C09" in capsys.readouterr().out


@pytest.mark.skipif(not (REPO_CONTENT / "manifest.json").exists(), reason="repository content/ not present")
def test_repository_content_is_valid():
    reports = validate_tree(REPO_CONTENT)
    manifest = json.loads((REPO_CONTENT / "manifest.json").read_text(encoding="utf-8"))
    assert len(reports) == len(manifest["chapters"])
    assert [e for r in reports for e in r.errors] == []
