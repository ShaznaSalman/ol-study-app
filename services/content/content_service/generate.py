"""Command line: python -m content_service.generate [--chapter ID] [--kind questions|answers|notes|activities|practical|all]

Builds the printable PDFs from database content and uploads new versions to the papers bucket.
Reads SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY from the environment (or .env).
"""

from __future__ import annotations

import argparse
import sys

from .papers.builders import KINDS
from .papers.generate import generate
from .settings import load_settings
from .supabase_client import SupabaseClient, SupabaseError


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Generate printable papers from the database.")
    ap.add_argument("--chapter", help="one chapter, e.g. SL_OL.SCI.G10.C09 (default: all)")
    ap.add_argument("--kind", default="all", choices=[*KINDS, "all"])
    ap.add_argument("--medium", default="en", choices=["en", "si", "ta"])
    args = ap.parse_args(argv)

    settings = load_settings()
    kinds = KINDS if args.kind == "all" else (args.kind,)
    try:
        with SupabaseClient(settings.supabase_url, settings.supabase_service_role_key) as client:
            results = generate(client, args.chapter, kinds, args.medium)
    except (SupabaseError, LookupError) as exc:
        print(f"Generation stopped: {exc}")
        return 2
    for r in results:
        print(r.line())
    done = sum(r.status == "uploaded" for r in results)
    skipped = sum(r.status == "skipped" for r in results)
    print(f"{done} uploaded, {skipped} skipped (unchanged)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
