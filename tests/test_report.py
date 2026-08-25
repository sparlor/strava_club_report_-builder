"""Tests for strava_club_report.report module."""

import csv
import io
import os
import tempfile

from strava_club_report.report import generate_csv, generate_html, save_report

SAMPLE_ACTIVITIES = [
    {
        "athlete": {"firstname": "Jane", "lastname": "Doe"},
        "name": "Morning Run",
        "type": "Run",
        "distance": 5000,
        "moving_time": 1800,
        "elapsed_time": 1900,
        "total_elevation_gain": 50,
    },
    {
        "athlete": {"firstname": "John", "lastname": "Smith"},
        "name": "Evening Ride",
        "type": "Ride",
        "distance": 20000,
        "moving_time": 3600,
        "elapsed_time": 3700,
        "total_elevation_gain": 100,
    },
]


class TestGenerateCsv:
    def test_returns_string(self):
        result = generate_csv(SAMPLE_ACTIVITIES)
        assert isinstance(result, str)

    def test_has_header_row(self):
        result = generate_csv(SAMPLE_ACTIVITIES)
        reader = csv.DictReader(io.StringIO(result))
        assert "athlete_name" in reader.fieldnames
        assert "distance_km" in reader.fieldnames

    def test_correct_row_count(self):
        result = generate_csv(SAMPLE_ACTIVITIES)
        reader = csv.DictReader(io.StringIO(result))
        rows = list(reader)
        assert len(rows) == 2

    def test_distance_converted_to_km(self):
        result = generate_csv(SAMPLE_ACTIVITIES)
        reader = csv.DictReader(io.StringIO(result))
        rows = list(reader)
        assert float(rows[0]["distance_km"]) == 5.0

    def test_empty_activities(self):
        result = generate_csv([])
        reader = csv.DictReader(io.StringIO(result))
        assert list(reader) == []


class TestGenerateHtml:
    def test_returns_html_string(self):
        result = generate_html(SAMPLE_ACTIVITIES, club_id="123")
        assert "<!DOCTYPE html>" in result
        assert "<table>" in result

    def test_contains_activity_data(self):
        result = generate_html(SAMPLE_ACTIVITIES)
        assert "Jane Doe" in result
        assert "Morning Run" in result

    def test_total_count_shown(self):
        result = generate_html(SAMPLE_ACTIVITIES)
        assert "Total activities: 2" in result

    def test_club_id_in_title(self):
        result = generate_html(SAMPLE_ACTIVITIES, club_id="99")
        assert "99" in result

    def test_empty_activities(self):
        result = generate_html([])
        assert "Total activities: 0" in result


class TestSaveReport:
    def test_creates_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "sub", "report.csv")
            save_report("hello", path)
            assert os.path.isfile(path)
            assert open(path).read() == "hello"
