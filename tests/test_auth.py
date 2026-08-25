"""Tests for strava_club_report.auth module."""

import pytest
import requests

from unittest.mock import MagicMock, patch

from strava_club_report.auth import get_access_token


def _mock_response(json_data, status_code=200):
    mock = MagicMock()
    mock.status_code = status_code
    mock.json.return_value = json_data
    mock.raise_for_status = MagicMock()
    if status_code >= 400:
        mock.raise_for_status.side_effect = requests.HTTPError(response=mock)
    return mock


class TestGetAccessToken:
    def test_returns_access_token(self):
        mock_resp = _mock_response({"access_token": "abc123", "token_type": "Bearer"})
        with patch("strava_club_report.auth.requests.post", return_value=mock_resp) as mock_post:
            token = get_access_token("cid", "csecret", "refresh")
        assert token == "abc123"
        mock_post.assert_called_once()
        call_kwargs = mock_post.call_args
        assert call_kwargs[1]["data"]["grant_type"] == "refresh_token"

    def test_raises_value_error_when_token_missing(self):
        mock_resp = _mock_response({"error": "bad_refresh_token"})
        with patch("strava_club_report.auth.requests.post", return_value=mock_resp):
            with pytest.raises(ValueError, match="No access_token"):
                get_access_token("cid", "csecret", "bad")

    def test_raises_http_error_on_bad_status(self):
        mock_resp = _mock_response({}, status_code=401)
        with patch("strava_club_report.auth.requests.post", return_value=mock_resp):
            with pytest.raises(requests.HTTPError):
                get_access_token("cid", "csecret", "refresh")
