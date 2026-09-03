"""Live import against a real (local or preview) Supabase. Skipped unless INTEGRATION_SUPABASE_URL is set.

    INTEGRATION_SUPABASE_URL=http://localhost:54321 INTEGRATION_SERVICE_ROLE_KEY=... pytest -q -k integration

Never point this at production: it imports and publishes the whole bank.
"""

from __future__ import annotations

import json
import os

import httpx
import pytest

from content_service.importer import run_import
from content_service.supabase_client import SupabaseClient
from tests.conftest import REPO_CONTENT

URL = os.environ.get("INTEGRATION_SUPABASE_URL")
KEY = os.environ.get("INTEGRATION_SERVICE_ROLE_KEY", "")
pytestmark = pytest.mark.skipif(not URL, reason="set INTEGRATION_SUPABASE_URL to run against a real Supabase")


def count(table: str, **filters: str) -> int:
    params = {"select": "*", **filters}
    r = httpx.head(f"{URL}/rest/v1/{table}", params=params,
                   headers={"apikey": KEY, "Authorization": f"Bearer {KEY}", "Prefer": "count=exact"})
    r.raise_for_status()
    return int(r.headers["content-range"].split("/")[1])


def test_integration_import_matches_manifest_and_is_idempotent():
    manifest = json.loads((REPO_CONTENT / "manifest.json").read_text(encoding="utf-8"))
    with SupabaseClient(URL, KEY) as client:
        run_import(client, REPO_CONTENT, publish=True)
        for ch in manifest["chapters"]:
            for kind in ("mcq", "one_word", "structured", "diagram"):
                got = count("questions", chapter_id=f"eq.{ch['id']}", kind=f"eq.{kind}", active="is.true")
                assert got == ch["counts"][kind], (ch["id"], kind)
        assert count("answer_keys") == count("questions")
        again = run_import(client, REPO_CONTENT, publish=True)
    assert again.total_changes == 0
    assert all(c.images_uploaded == 0 for c in again.chapters)
