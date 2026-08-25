"""Tests for strava_club_report.client module."""

from unittest.mock import MagicMock, patch

from strava_club_report.client import get_club_activities


def _mock_get(pages):
    responses = []
    for page_data in pages:
        mock = MagicMock()
        mock.raise_for_status = MagicMock()
        mock.json.return_value = page_data
        responses.append(mock)
    return responses


class TestGetClubActivities:
    def test_single_page(self):
        activities = [{"id": 1}, {"id": 2}]
        with patch(
            "strava_club_report.client.requests.get",
            return_value=_mock_get([activities])[0],
        ):
            result = get_club_activities("token", "42")
        assert result == activities

    def test_pagination_stops_on_empty(self):
        page1 = [{"id": i} for i in range(200)]
        page2 = []
        side_effects = _mock_get([page1, page2])
        with patch(
            "strava_club_report.client.requests.get", side_effect=side_effects
        ):
            result = get_club_activities("token", "42", per_page=200)
        assert len(result) == 200

    def test_pagination_stops_when_partial_page(self):
        page1 = [{"id": i} for i in range(50)]
        side_effects = _mock_get([page1])
        with patch(
            "strava_club_report.client.requests.get", side_effect=side_effects
        ):
            result = get_club_activities("token", "42", per_page=200)
        assert len(result) == 50

    def test_bearer_token_in_header(self):
        with patch(
            "strava_club_report.client.requests.get",
            return_value=_mock_get([[]])[0],
        ) as mock_get:
            get_club_activities("mytoken", "99")
        headers = mock_get.call_args[1]["headers"]
        assert headers["Authorization"] == "Bearer mytoken"
