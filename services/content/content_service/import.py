"""Command line: python -m content_service.import --root ../../content [--chapter ID] [--dry-run] [--publish] [--no-papers]

After a real import, printable papers are regenerated for the imported chapters (unchanged ones are skipped).

Reads SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY from the environment (or .env).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .importer import ValidationFailed, run_import
from .papers.generate import generate
from .settings import load_settings
from .supabase_client import SupabaseClient, SupabaseError


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Import the question bank into Supabase.")
    ap.add_argument("--root", default=None, help="content folder (default: CONTENT_ROOT)")
    ap.add_argument("--chapter", help="import one chapter, e.g. SL_OL.SCI.G10.C09")
    ap.add_argument("--dry-run", action="store_true", help="report what would change, then roll back")
    ap.add_argument("--publish", action="store_true", help="mark imported chapters as published")
    ap.add_argument("--no-papers", action="store_true", help="do not regenerate printable papers afterwards")
    args = ap.parse_args(argv)

    settings = load_settings()
    root = Path(args.root or settings.content_root)
    try:
        with SupabaseClient(settings.supabase_url, settings.supabase_service_role_key) as client:
            report = run_import(client, root, args.chapter, dry_run=args.dry_run, publish=args.publish)
            papers = [] if args.dry_run or args.no_papers else [
                r for ch in report.chapters for r in generate(client, ch.chapter_id)]
    except ValidationFailed as exc:
        print("Validation failed; nothing was imported:")
        for e in exc.errors:
            print("  - " + e)
        return 1
    except SupabaseError as exc:
        print(f"Import stopped: {exc}")
        return 2

    for ch in report.chapters:
        print(ch.line())
    mode = "DRY RUN (rolled back)" if report.dry_run else "imported"
    print(f"{len(report.chapters)} chapter(s) {mode}; {report.total_changes} row change(s)")
    if papers:
        print(f"papers: {sum(r.status == 'uploaded' for r in papers)} uploaded, "
              f"{sum(r.status == 'skipped' for r in papers)} unchanged")
    return 0


if __name__ == "__main__":
    sys.exit(main())
