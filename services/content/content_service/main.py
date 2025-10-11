"""FastAPI application entry point.

Routes: GET /health; POST /admin/import (stage 5), /admin/plan-emails (stage 11), /admin/verify-uploads and
/admin/reconcile-uploads (stage 15), bearer ADMIN_API_TOKEN;
GET /papers/{id}/download and GET /chapters/{id}/class-set (stage 9, the user's Supabase JWT).
"""

from __future__ import annotations

import asyncio
import hmac
import logging
import os
import re
import uuid
from collections.abc import Callable
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Annotated, Any

import pymupdf
from fastapi import BackgroundTasks, Depends, FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from pydantic import BaseModel, ConfigDict

from . import __version__
from .accounts import process_deletions
from .auth import TokenVerifier, Unauthorized, User
from .importer import ValidationFailed, run_import
from .papers.generate import generate
from .papers.watermark import stamp
from .plan_email import send_all, send_reminders
from .settings import Settings, load_settings
from .supabase_client import SupabaseClient, SupabaseError
from .uploads import reconcile, verify_pending

log = logging.getLogger("content_service")
ANSWERS_UNLOCK = 20          # questions a student must answer in a chapter to download its answers
STAFF = ("teacher", "admin")


class ImportRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    chapter_id: str | None = None
    publish: bool = False
    dry_run: bool = False


def get_settings(request: Request) -> Settings:
    return request.app.state.settings


SettingsDep = Annotated[Settings, Depends(get_settings)]


def require_admin(settings: SettingsDep, authorization: Annotated[str, Header()] = "") -> None:
    """Bearer token check in constant time. A missing or wrong token gets the same 401."""
    scheme, _, token = authorization.partition(" ")
    if scheme.lower() != "bearer" or not hmac.compare_digest(token.encode(), settings.admin_api_token.encode()):
        raise HTTPException(status_code=401, detail="unauthorized", headers={"WWW-Authenticate": "Bearer"})


def _unauthorized(reason: str) -> HTTPException:
    return HTTPException(status_code=401, detail="unauthorized",
                         headers={"WWW-Authenticate": f'Bearer error="{reason}"'})


def require_user(request: Request, authorization: Annotated[str, Header()] = "") -> User:
    """The signed-in user from their Supabase access token; expired or tampered tokens get 401."""
    scheme, _, token = authorization.partition(" ")
    if scheme.lower() != "bearer" or not token:
        raise _unauthorized("invalid_request")
    try:
        return request.app.state.verifier.verify(token)
    except Unauthorized as exc:
        raise _unauthorized("invalid_token") from exc


UserDep = Annotated[User, Depends(require_user)]


def default_client_factory(settings: Settings) -> SupabaseClient:
    return SupabaseClient(settings.supabase_url, settings.supabase_service_role_key)


def default_verifier_factory(settings: Settings) -> TokenVerifier:
    return TokenVerifier(settings.supabase_url, settings.supabase_jwt_secret)


def ascii_filename(*parts: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", "-".join(parts)).strip("-") + ".pdf"


def pdf_response(data: bytes, filename: str) -> Response:
    return Response(data, media_type="application/pdf", headers={
        "Content-Disposition": f'attachment; filename="{filename}"',
        "Cache-Control": "private, no-store",
    })


def _generate_in_background(client_factory: Callable[[Settings], SupabaseClient], settings: Settings,
                            chapter_ids: list[str]) -> None:
    """After an import: regenerate papers whose content changed (unchanged ones are skipped)."""
    client = client_factory(settings)
    try:
        for cid in chapter_ids:
            for r in generate(client, cid):
                if r.status == "uploaded":
                    log.info("paper %s", r.line())
    except Exception:
        log.exception("paper generation after import failed")
    finally:
        client.close()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Fail fast: a deployment without its configuration never starts serving.
    app.state.settings = load_settings()
    if app.state.settings.sentry_dsn:
        _init_sentry(app.state.settings)
    yield


def _init_sentry(settings: Settings) -> None:  # pragma: no cover - needs the optional dependency
    try:
        import sentry_sdk
    except ImportError:
        return
    sentry_sdk.init(
        dsn=settings.sentry_dsn,
        environment=settings.environment,
        send_default_pii=False,  # never attach user identifiers or IPs
        traces_sample_rate=0.0,
    )


def _check_access(access: dict[str, Any] | None) -> dict[str, Any]:
    if not access or (not access["published"] and access["role"] != "admin"):
        raise HTTPException(status_code=404, detail="not_found")
    if not access.get("handle"):
        raise HTTPException(status_code=403, detail="onboarding_required")
    return access


def create_app(client_factory: Callable[[Settings], SupabaseClient] = default_client_factory,
               verifier_factory: Callable[[Settings], TokenVerifier] = default_verifier_factory) -> FastAPI:
    @asynccontextmanager
    async def app_lifespan(app: FastAPI):
        async with lifespan(app):
            app.state.verifier = verifier_factory(app.state.settings)
            task = None
            if app.state.settings.verify_uploads_interval > 0:
                task = asyncio.create_task(_verify_loop(app.state.settings))
            yield
            if task:
                task.cancel()

    async def _verify_loop(settings: Settings) -> None:
        """Checks new uploads' first bytes every few seconds (rejects fakes within a minute)."""
        def once() -> None:
            client = client_factory(settings)
            try:
                verify_pending(client)
            finally:
                client.close()
        while True:
            try:
                await asyncio.to_thread(once)
            except Exception:
                log.exception("upload check failed")
            await asyncio.sleep(settings.verify_uploads_interval)

    app = FastAPI(title="OL Study App content service", version=__version__, lifespan=app_lifespan)
    origins = [o.strip() for o in os.environ.get("WEB_ORIGINS", "http://localhost:3000").split(",") if o.strip()]
    app.add_middleware(CORSMiddleware, allow_origins=origins, allow_methods=["GET"],
                       allow_headers=["Authorization"], expose_headers=["Content-Disposition"], max_age=3600)

    @app.get("/health")
    def health() -> dict[str, str]:
        # commit lets CI wait until the deployment that contains new content is live before importing.
        return {"status": "ok", "version": __version__, "env": os.environ.get("ENVIRONMENT", "development"),
                "commit": os.environ.get("RAILWAY_GIT_COMMIT_SHA", os.environ.get("GIT_COMMIT_SHA", ""))}

    @app.post("/admin/import", dependencies=[Depends(require_admin)])
    def admin_import(body: ImportRequest, settings: SettingsDep, background: BackgroundTasks) -> dict:
        # Sync route: FastAPI runs it in a worker thread, so a long import does not block /health.
        client = client_factory(settings)
        try:
            report = run_import(client, Path(settings.content_root), body.chapter_id,
                                dry_run=body.dry_run, publish=body.publish)
        except ValidationFailed as exc:
            raise HTTPException(status_code=422, detail={"validation_errors": exc.errors}) from exc
        except SupabaseError as exc:
            raise HTTPException(status_code=502, detail=str(exc)) from exc
        finally:
            client.close()
        if not body.dry_run and settings.generate_after_import and report.chapters:
            background.add_task(_generate_in_background, client_factory, settings,
                                [c.chapter_id for c in report.chapters])
        return report.as_dict()

    @app.post("/admin/plan-emails", dependencies=[Depends(require_admin)])
    def plan_emails(settings: SettingsDep, dry_run: bool = False) -> dict:
        """Monday plan emails (stage 11). Counts only in the response; never addresses."""
        client = client_factory(settings)
        try:
            report = send_all(client, settings, dry_run=dry_run)
        except SupabaseError as exc:
            raise HTTPException(status_code=502, detail="supabase_unavailable") from exc
        finally:
            client.close()
        return {"sent": report.sent, "skipped": report.skipped, "failed": report.failed, "dry_run": report.dry_run}

    @app.post("/admin/assignment-reminders", dependencies=[Depends(require_admin)])
    def assignment_reminders(settings: SettingsDep, dry_run: bool = False) -> dict:
        """Daily (stage 14): students under 50% of an assignment due in two days. Counts only."""
        client = client_factory(settings)
        try:
            report = send_reminders(client, settings, dry_run=dry_run)
        except SupabaseError as exc:
            raise HTTPException(status_code=502, detail="supabase_unavailable") from exc
        finally:
            client.close()
        return {"sent": report.sent, "skipped": report.skipped, "failed": report.failed, "dry_run": report.dry_run}

    @app.post("/admin/process-deletions", dependencies=[Depends(require_admin)])
    def deletions(settings: SettingsDep) -> dict:
        """Every 6 hours (stage 18): finish account deletions (files, auth user, confirmation email)."""
        client = client_factory(settings)
        try:
            return process_deletions(client, settings).__dict__
        finally:
            client.close()

    @app.post("/admin/verify-uploads", dependencies=[Depends(require_admin)])
    def verify_uploads(settings: SettingsDep) -> dict:
        client = client_factory(settings)
        try:
            return verify_pending(client).__dict__
        finally:
            client.close()

    @app.post("/admin/reconcile-uploads", dependencies=[Depends(require_admin)])
    def reconcile_uploads(settings: SettingsDep) -> dict:
        """Nightly (.github/workflows/nightly.yml): orphans both ways and deleted accounts' files."""
        client = client_factory(settings)
        try:
            return reconcile(client).__dict__
        finally:
            client.close()

    @app.get("/papers/{paper_id}/download")
    def download_paper(paper_id: str, user: UserDep, settings: SettingsDep) -> Response:
        """A watermarked copy of one generated paper. Answers: staff, or students with 20+ answers."""
        try:
            uuid.UUID(paper_id)
        except ValueError as exc:
            raise HTTPException(status_code=404, detail="not_found") from exc
        client = client_factory(settings)
        try:
            access = _check_access(client.rpc("paper_access", {"p_user_id": user.id, "p_paper_id": paper_id}))
            # marking schemes of past papers are public examination material: only chapter answers are locked
            if (access["kind"] == "answers" and access["role"] not in STAFF
                    and access["answered"] < ANSWERS_UNLOCK):
                raise HTTPException(status_code=403, detail="answers_locked")
            pdf = client.download("papers", access["storage_path"])
        except SupabaseError as exc:
            raise HTTPException(status_code=502, detail="storage_unavailable") from exc
        finally:
            client.close()
        name = ascii_filename(access["chapter_id"] or "paper", access["kind"], access["medium"])
        return pdf_response(stamp(pdf, access["handle"]), name)

    @app.get("/chapters/{chapter_id}/class-set")
    def class_set(chapter_id: str, user: UserDep, settings: SettingsDep, class_id: str | None = None) -> Response:
        """Teachers and admins. With class_id: the question paper once per class member plus one
        answers PDF, watermarked with the class code (stage 14). Without: one copy of each, with
        the teacher's handle."""
        client = client_factory(settings)
        copies, mark, label = 1, None, "Downloaded by"
        try:
            rows = client.select("papers", {"chapter_id": f"eq.{chapter_id}", "medium": "eq.en",
                                            "kind": "in.(questions,answers)", "select": "id,kind,storage_path"})
            by_kind = {r["kind"]: r for r in rows}
            if "questions" not in by_kind or "answers" not in by_kind:
                raise HTTPException(status_code=404, detail="not_found")
            access = _check_access(client.rpc("paper_access", {"p_user_id": user.id,
                                                               "p_paper_id": by_kind["questions"]["id"]}))
            if access["role"] not in STAFF:
                raise HTTPException(status_code=403, detail="teachers_only")
            if class_id is not None:
                try:
                    uuid.UUID(class_id)
                except ValueError as exc:
                    raise HTTPException(status_code=404, detail="not_found") from exc
                info = client.rpc("class_set_info", {"p_user_id": user.id, "p_class_id": class_id})
                if not info:
                    raise HTTPException(status_code=403, detail="not_your_class")
                copies, mark, label = max(1, min(60, int(info["members"]))), info["code"], "Class set"
            parts = [client.download("papers", by_kind[k]["storage_path"]) for k in ("questions", "answers")]
        except SupabaseError as exc:
            raise HTTPException(status_code=502, detail="storage_unavailable") from exc
        finally:
            client.close()
        with pymupdf.open() as merged:
            with pymupdf.open(stream=parts[0], filetype="pdf") as questions:
                for _ in range(copies):
                    merged.insert_pdf(questions)
            with pymupdf.open(stream=parts[1], filetype="pdf") as answers:
                merged.insert_pdf(answers)
            combined = merged.tobytes(garbage=3, deflate=True)
        stamped = stamp(combined, mark or access["handle"], label=label)
        return pdf_response(stamped, ascii_filename(chapter_id, "class-set", *( [mark] if mark else [])))

    return app


app = create_app()
