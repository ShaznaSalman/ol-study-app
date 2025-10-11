"""Environment configuration.

Every variable the service needs is declared here. Startup fails with a clear message if a
required one is missing, so a misconfigured deployment never runs half-working.
"""

from __future__ import annotations

from pydantic import Field, ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # Supabase project. The service-role key lives ONLY here, never in the web app.
    supabase_url: str = Field(..., description="Project URL, e.g. https://abcd.supabase.co")
    supabase_service_role_key: str = Field(..., description="Service-role key (server secret)")
    supabase_jwt_secret: str = Field(
        "", description="Legacy HS256 JWT secret; leave empty when the project signs tokens with JWKS keys"
    )

    # Weekly plan email (stage 11). Without an API key the sender runs as a dry run.
    resend_api_key: str = Field("", description="Resend API key; empty = dry run")
    email_from: str = Field("OL Study App <plans@example.com>", description="Sender, on a domain verified in Resend")
    web_url: str = Field("http://localhost:3000", description="Public web app URL for links in emails")

    # Student uploads (stage 15): seconds between byte checks of new files; 0 turns the loop off.
    verify_uploads_interval: int = Field(20, ge=0, description="Upload check interval in seconds (0 = off)")

    # Generate printable papers in the background after each successful /admin/import.
    generate_after_import: bool = Field(True, description="Run paper generation after an import")

    # Shared secret for admin routes such as POST /admin/import (stage 5).
    admin_api_token: str = Field(..., min_length=24, description="Random bearer token for admin routes")

    # Where the question bank lives on disk relative to the repository root.
    content_root: str = Field("../../content", description="Path to the content/ folder")

    environment: str = Field("development", description="development | preview | production")
    sentry_dsn: str = Field("", description="Sentry DSN; empty disables error reporting")


def load_settings() -> Settings:
    try:
        return Settings()  # type: ignore[call-arg]
    except ValidationError as exc:  # pragma: no cover - exercised manually
        missing = ", ".join(str(e["loc"][0]).upper() for e in exc.errors())
        raise SystemExit(
            f"content-service: missing or invalid environment variables: {missing}. "
            "See services/content/.env.example."
        ) from exc
