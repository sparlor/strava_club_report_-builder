"""Command-line entry point for Strava Club Report Builder."""

import argparse
import os
import sys

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from strava_club_report.auth import get_access_token
from strava_club_report.client import get_club_activities
from strava_club_report.report import generate_csv, generate_html, save_report


def _require_env(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        print(f"ERROR: Environment variable {name!r} is not set.", file=sys.stderr)
        sys.exit(1)
    return value


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(
        description="Generate a club activity report from the Strava API."
    )
    parser.add_argument(
        "--format",
        choices=["csv", "html", "both"],
        default="both",
        help="Output format (default: both)",
    )
    parser.add_argument(
        "--output-dir",
        default="reports",
        help="Directory to write report files (default: reports/)",
    )
    parser.add_argument(
        "--per-page",
        type=int,
        default=200,
        help="Activities per API page (max 200, default: 200)",
    )
    parser.add_argument(
        "--max-pages",
        type=int,
        default=10,
        help="Maximum number of pages to fetch (default: 10)",
    )
    args = parser.parse_args(argv)

    client_id = _require_env("STRAVA_CLIENT_ID")
    client_secret = _require_env("STRAVA_CLIENT_SECRET")
    refresh_token = _require_env("STRAVA_REFRESH_TOKEN")
    club_id = _require_env("STRAVA_CLUB_ID")

    print("Authenticating with Strava…")
    access_token = get_access_token(client_id, client_secret, refresh_token)

    print(f"Fetching activities for club {club_id}…")
    activities = get_club_activities(
        access_token,
        club_id,
        per_page=args.per_page,
        max_pages=args.max_pages,
    )
    print(f"Retrieved {len(activities)} activities.")

    if args.format in ("csv", "both"):
        csv_path = os.path.join(args.output_dir, f"club_{club_id}_activities.csv")
        save_report(generate_csv(activities), csv_path)
        print(f"CSV report written to {csv_path}")

    if args.format in ("html", "both"):
        html_path = os.path.join(args.output_dir, f"club_{club_id}_activities.html")
        save_report(generate_html(activities, club_id), html_path)
        print(f"HTML report written to {html_path}")


if __name__ == "__main__":
    main()
