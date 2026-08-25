# strava_club_report_-builder

A Python tool that connects to the **Strava API** to fetch club activities and generate reports in CSV and HTML formats.

---

## Features

- **OAuth2 authentication** via Strava's refresh-token flow (no browser required after initial setup)
- **Paginated activity fetching** for any Strava club
- **CSV report** — machine-readable, suitable for spreadsheets or further analysis
- **HTML report** — human-readable, styled table ready to share or open in a browser
- Simple **command-line interface**

---

## Requirements

- Python 3.8+
- A [Strava API application](https://www.strava.com/settings/api) with a valid refresh token

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Setup

1. Copy `.env.example` to `.env` and fill in your credentials:

   ```bash
   cp .env.example .env
   ```

   ```
   STRAVA_CLIENT_ID=<your client id>
   STRAVA_CLIENT_SECRET=<your client secret>
   STRAVA_REFRESH_TOKEN=<your refresh token>
   STRAVA_CLUB_ID=<your club id>
   ```

   > **How to get a refresh token**: follow [Strava's OAuth2 guide](https://developers.strava.com/docs/authentication/) and request the `activity:read` scope for club data.

2. Find your club ID in the URL when you visit your club page on Strava:  
   `https://www.strava.com/clubs/<club_id>`

---

## Usage

```bash
python main.py [--format csv|html|both] [--output-dir reports] [--per-page 200] [--max-pages 10]
```

| Flag | Default | Description |
|------|---------|-------------|
| `--format` | `both` | Output format: `csv`, `html`, or `both` |
| `--output-dir` | `reports/` | Directory to write output files |
| `--per-page` | `200` | Activities per API page (max 200) |
| `--max-pages` | `10` | Maximum pages to fetch |

**Example**:

```bash
python main.py --format both --output-dir reports
```

Output files are written to `reports/club_<club_id>_activities.csv` and `reports/club_<club_id>_activities.html`.

---

## Project structure

```
strava_club_report/
    __init__.py      — package
    auth.py          — Strava OAuth2 token refresh
    client.py        — API client: fetch club activities
    report.py        — CSV and HTML report generation
main.py              — CLI entry point
tests/
    test_auth.py
    test_client.py
    test_report.py
requirements.txt
.env.example
```

---

## Running tests

```bash
pip install pytest
python -m pytest tests/ -v
```
