from __future__ import annotations

from pathlib import Path

import httpx
import pytest
from fastapi.testclient import TestClient

from content_service.main import create_app
from content_service.supabase_client import SupabaseClient
from tests.conftest import make_chapter, write_tree

TOKEN = "test-admin-token-at-least-24-chars"


@pytest.fixture
def api(fake_supabase, content_root: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("ADMIN_API_TOKEN", TOKEN)
    monkeypatch.setenv("CONTENT_ROOT", str(content_root))
    app = create_app(lambda s: SupabaseClient(s.supabase_url, s.supabase_service_role_key,
                                              transport=httpx.MockTransport(fake_supabase.handler)))
    with TestClient(app) as c:
        yield c


def test_missing_token_is_rejected(api, fake_supabase):
    r = api.post("/admin/import", json={})
    assert r.status_code == 401 and fake_supabase.rpc_calls == []


def test_wrong_token_is_rejected(api, fake_supabase):
    r = api.post("/admin/import", json={}, headers={"Authorization": "Bearer " + "x" * len(TOKEN)})
    assert r.status_code == 401 and fake_supabase.rpc_calls == []


def test_import_with_token(api, fake_supabase):
    auth = {"Authorization": f"Bearer {TOKEN}"}
    dry = api.post("/admin/import", json={"dry_run": True}, headers=auth)
    assert dry.status_code == 200 and dry.json()["dry_run"] is True
    real = api.post("/admin/import", json={"publish": True}, headers=auth)
    assert real.status_code == 200
    body = real.json()
    assert body["total_changes"] > 0 and body["chapters"][0]["chapter_id"] == "SL_OL.SCI.G10.C09"
    again = api.post("/admin/import", json={}, headers=auth)
    assert again.json()["total_changes"] == 0


def test_unknown_body_field_is_rejected(api):
    r = api.post("/admin/import", json={"chapter": "x"}, headers={"Authorization": f"Bearer {TOKEN}"})
    assert r.status_code == 422


def test_invalid_content_returns_422_with_reasons(fake_supabase, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    write_tree(tmp_path, [make_chapter(n_mcq=99)])
    monkeypatch.setenv("ADMIN_API_TOKEN", TOKEN)
    monkeypatch.setenv("CONTENT_ROOT", str(tmp_path))
    app = create_app(lambda s: SupabaseClient(s.supabase_url, s.supabase_service_role_key,
                                              transport=httpx.MockTransport(fake_supabase.handler)))
    with TestClient(app) as c:
        r = c.post("/admin/import", json={}, headers={"Authorization": f"Bearer {TOKEN}"})
    assert r.status_code == 422
    assert any("99 MCQs" in e for e in r.json()["detail"]["validation_errors"])
    assert fake_supabase.rpc_calls == []
