"""Minimal Supabase REST client for the service role (PostgREST tables and RPC, Storage).

Never uses the anon key. Never logs request bodies (they contain answer keys).
"""

from __future__ import annotations

import mimetypes
from typing import Any, Self

import httpx


class SupabaseError(RuntimeError):
    pass


class SupabaseClient:
    def __init__(self, url: str, service_role_key: str, transport: httpx.BaseTransport | None = None,
                 timeout: float = 120.0) -> None:
        self._http = httpx.Client(
            base_url=url.rstrip("/"),
            headers={"apikey": service_role_key, "Authorization": f"Bearer {service_role_key}"},
            transport=transport,
            timeout=timeout,
        )

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def _check(self, resp: httpx.Response, what: str) -> httpx.Response:
        if resp.status_code >= 300:
            # The response body is the database error message, never the request payload.
            raise SupabaseError(f"{what} failed with HTTP {resp.status_code}: {resp.text[:500]}")
        return resp

    def import_chapter(self, payload: dict[str, Any], publish: bool, dry_run: bool) -> dict[str, Any]:
        resp = self._http.post("/rest/v1/rpc/import_chapter",
                               json={"p_payload": payload, "p_publish": publish, "p_dry_run": dry_run})
        return self._check(resp, f"import_chapter({payload['chapter']['id']})").json()

    def content_file_hashes(self) -> dict[str, str]:
        resp = self._http.get("/rest/v1/content_files", params={"select": "path,sha256"})
        return {row["path"]: row["sha256"] for row in self._check(resp, "read content_files").json()}

    def record_content_files(self, rows: list[dict[str, Any]]) -> None:
        if not rows:
            return
        resp = self._http.post("/rest/v1/content_files", json=rows,
                               headers={"Prefer": "resolution=merge-duplicates,return=minimal"})
        self._check(resp, "write content_files")

    def upload_image(self, path: str, data: bytes) -> None:
        ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
        resp = self._http.post(f"/storage/v1/object/content-images/{path}", content=data,
                               headers={"Content-Type": ctype, "x-upsert": "true", "Cache-Control": "max-age=3600"})
        self._check(resp, f"upload {path}")

    # ---- generic PostgREST reads/writes (stage 9) -------------------------------------------
    def select(self, table: str, params: dict[str, str]) -> list[dict[str, Any]]:
        return self._check(self._http.get(f"/rest/v1/{table}", params=params), f"read {table}").json()

    def select_one(self, table: str, params: dict[str, str]) -> dict[str, Any] | None:
        rows = self.select(table, {**params, "limit": "1"})
        return rows[0] if rows else None

    def upsert(self, table: str, rows: list[dict[str, Any]], on_conflict: str) -> None:
        resp = self._http.post(f"/rest/v1/{table}", params={"on_conflict": on_conflict}, json=rows,
                               headers={"Prefer": "resolution=merge-duplicates,return=minimal"})
        self._check(resp, f"write {table}")

    def delete_rows(self, table: str, params: dict[str, str]) -> None:
        self._check(self._http.delete(f"/rest/v1/{table}", params=params), f"delete from {table}")

    def rpc(self, name: str, args: dict[str, Any]) -> Any:
        resp = self._check(self._http.post(f"/rest/v1/rpc/{name}", json=args), f"rpc {name}")
        return resp.json() if resp.content else None     # void functions answer 204 with no body

    # ---- storage --------------------------------------------------------------------------
    def download(self, bucket: str, path: str) -> bytes:
        return self._check(self._http.get(f"/storage/v1/object/{bucket}/{path}"), f"download {bucket}/{path}").content

    def upload(self, bucket: str, path: str, data: bytes, content_type: str) -> None:
        resp = self._http.post(f"/storage/v1/object/{bucket}/{path}", content=data,
                               headers={"Content-Type": content_type, "x-upsert": "true"})
        self._check(resp, f"upload {bucket}/{path}")

    def remove(self, bucket: str, paths: list[str]) -> None:
        if paths:
            resp = self._http.request("DELETE", f"/storage/v1/object/{bucket}", json={"prefixes": paths})
            self._check(resp, f"remove from {bucket}")

    def insert(self, table: str, rows: list[dict[str, Any]]) -> None:
        resp = self._http.post(f"/rest/v1/{table}", json=rows, headers={"Prefer": "return=minimal"})
        self._check(resp, f"insert into {table}")

    def update(self, table: str, params: dict[str, str], values: dict[str, Any]) -> None:
        resp = self._http.patch(f"/rest/v1/{table}", params=params, json=values, headers={"Prefer": "return=minimal"})
        self._check(resp, f"update {table}")

    def delete_auth_user(self, user_id: str) -> None:
        """Hard-deletes the Supabase Auth user; database rows cascade from auth.users."""
        resp = self._http.delete(f"/auth/v1/admin/users/{user_id}")
        if resp.status_code != 404:                 # already gone is fine
            self._check(resp, "delete auth user")

    def auth_email(self, user_id: str) -> str | None:
        """A user's email from Supabase Auth (admin API). Callers must never log it."""
        resp = self._check(self._http.get(f"/auth/v1/admin/users/{user_id}"), "read auth user")
        return resp.json().get("email")

    def download_head(self, bucket: str, path: str, n: int = 16) -> tuple[bytes, int] | None:
        """The first n bytes of an object and its total size, or None when it does not exist."""
        resp = self._http.get(f"/storage/v1/object/{bucket}/{path}", headers={"Range": f"bytes=0-{n - 1}"})
        if resp.status_code in (400, 404):
            return None
        self._check(resp, f"read {bucket}/{path}")
        total = resp.headers.get("Content-Range", "").rpartition("/")[2]
        return resp.content[:n], int(total) if total.isdigit() else len(resp.content)

    def list_objects(self, bucket: str, prefix: str = "") -> list[dict[str, Any]]:
        """Every entry directly under prefix (folders have id null), paging through 1000 at a time."""
        out, offset = [], 0
        while True:
            resp = self._http.post(f"/storage/v1/object/list/{bucket}", json={
                "prefix": prefix, "limit": 1000, "offset": offset, "sortBy": {"column": "name", "order": "asc"}})
            page = self._check(resp, f"list {bucket}/{prefix}").json()
            out += page
            if len(page) < 1000:
                return out
            offset += 1000
