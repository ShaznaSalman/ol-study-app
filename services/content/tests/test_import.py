from __future__ import annotations

import json
from pathlib import Path

import pytest

from content_service.importer import ValidationFailed, run_import
from tests.conftest import make_chapter, write_tree


def test_first_import_uploads_and_upserts(client, fake_supabase, content_root: Path):
    report = run_import(client, content_root, publish=True)
    assert [c.chapter_id for c in report.chapters] == ["SL_OL.SCI.G10.C09"]
    assert report.chapters[0].changed and report.chapters[0].images_uploaded == 1
    assert fake_supabase.uploads == ["images/SCI/G10/ch09/force.png"]
    assert fake_supabase.rpc_calls[0]["p_publish"] is True
    assert fake_supabase.auth_headers == {"service-key"}  # only the service-role key is ever sent


def test_second_import_changes_nothing(client, fake_supabase, content_root: Path):
    run_import(client, content_root)
    again = run_import(client, content_root)
    assert again.total_changes == 0
    assert not again.chapters[0].changed
    assert len(fake_supabase.uploads) == 1  # the unchanged image is not uploaded twice
    assert again.chapters[0].line() == "SL_OL.SCI.G10.C09: unchanged"


def test_changed_image_is_reuploaded(client, fake_supabase, content_root: Path):
    run_import(client, content_root)
    (content_root / "images/SCI/G10/ch09/force.png").write_bytes(b"\x89PNG changed")
    report = run_import(client, content_root)
    assert report.chapters[0].images_uploaded == 1 and len(fake_supabase.uploads) == 2


def test_dry_run_uploads_nothing_and_asks_for_rollback(client, fake_supabase, content_root: Path):
    report = run_import(client, content_root, dry_run=True)
    assert fake_supabase.uploads == [] and fake_supabase.files == {}
    assert fake_supabase.rpc_calls[0]["p_dry_run"] is True
    assert report.dry_run and report.chapters[0].images_uploaded == 1  # reported as "would upload"


def test_invalid_content_imports_nothing(client, fake_supabase, tmp_path: Path):
    write_tree(tmp_path, [make_chapter(n_mcq=99)])
    with pytest.raises(ValidationFailed) as exc:
        run_import(client, tmp_path)
    assert any("99 MCQs" in e for e in exc.value.errors)
    assert fake_supabase.rpc_calls == [] and fake_supabase.uploads == []


def test_single_chapter_option(client, fake_supabase, tmp_path: Path):
    write_tree(tmp_path, [make_chapter(), make_chapter(chapter_id="SL_OL.SCI.G10.C10", with_image=False)])
    report = run_import(client, tmp_path, chapter_id="SL_OL.SCI.G10.C10")
    assert [c.chapter_id for c in report.chapters] == ["SL_OL.SCI.G10.C10"]


def test_report_never_contains_answers(client, content_root: Path):
    text = json.dumps(run_import(client, content_root).as_dict())
    assert "correct_index" not in text and "correct_text" not in text and "newton" not in text
