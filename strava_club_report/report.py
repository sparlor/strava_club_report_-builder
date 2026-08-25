"""Generate CSV and HTML reports from Strava club activity data."""

import csv
import html
import io
import os
from typing import Any, Dict, List

ACTIVITY_FIELDS = [
    "athlete_name",
    "name",
    "type",
    "distance_km",
    "moving_time_min",
    "elapsed_time_min",
    "total_elevation_gain_m",
]


def _athlete_name(activity: Dict[str, Any]) -> str:
    athlete = activity.get("athlete", {})
    first = athlete.get("firstname", "")
    last = athlete.get("lastname", "")
    return f"{first} {last}".strip()


def _normalize(activity: Dict[str, Any]) -> Dict[str, Any]:
    """Flatten and normalize a raw Strava activity dict."""
    return {
        "athlete_name": _athlete_name(activity),
        "name": activity.get("name", ""),
        "type": activity.get("type", ""),
        "distance_km": round(activity.get("distance", 0) / 1000, 2),
        "moving_time_min": round(activity.get("moving_time", 0) / 60, 1),
        "elapsed_time_min": round(activity.get("elapsed_time", 0) / 60, 1),
        "total_elevation_gain_m": activity.get("total_elevation_gain", 0),
    }


def generate_csv(activities: List[Dict[str, Any]]) -> str:
    """Return a CSV string for the given activities.

    Args:
        activities: Raw activity dicts from the Strava API.

    Returns:
        CSV-formatted string with a header row.
    """
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=ACTIVITY_FIELDS)
    writer.writeheader()
    for activity in activities:
        writer.writerow(_normalize(activity))
    return output.getvalue()


def generate_html(activities: List[Dict[str, Any]], club_id: str = "") -> str:
    """Return an HTML report string for the given activities.

    Args:
        activities: Raw activity dicts from the Strava API.
        club_id: Optional club ID used in the report title.

    Returns:
        A complete HTML document as a string.
    """
    title = html.escape(f"Strava Club Report{' — Club ' + club_id if club_id else ''}")
    rows = ""
    for activity in activities:
        norm = _normalize(activity)
        cells = "".join(
            f"<td>{html.escape(str(norm[f]))}</td>" for f in ACTIVITY_FIELDS
        )
        rows += f"<tr>{cells}</tr>\n"

    headers = "".join(
        f"<th>{html.escape(f.replace('_', ' ').title())}</th>"
        for f in ACTIVITY_FIELDS
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>{title}</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 2em; }}
    table {{ border-collapse: collapse; width: 100%; }}
    th, td {{ border: 1px solid #ccc; padding: 8px 12px; text-align: left; }}
    th {{ background: #f4f4f4; }}
    tr:nth-child(even) {{ background: #fafafa; }}
  </style>
</head>
<body>
  <h1>{title}</h1>
  <p>Total activities: {len(activities)}</p>
  <table>
    <thead><tr>{headers}</tr></thead>
    <tbody>
{rows}    </tbody>
  </table>
</body>
</html>
"""


def save_report(content: str, path: str) -> None:
    """Write ``content`` to ``path``, creating parent directories as needed."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)
