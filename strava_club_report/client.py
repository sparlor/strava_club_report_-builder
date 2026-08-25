"""Fetch club activities from the Strava API."""

from typing import Any, Dict, List

import requests

STRAVA_API_BASE = "https://www.strava.com/api/v3"


def get_club_activities(
    access_token: str,
    club_id: str,
    per_page: int = 200,
    max_pages: int = 10,
) -> List[Dict[str, Any]]:
    """Retrieve activities for a Strava club.

    Paginates through results until no more activities are returned or
    ``max_pages`` is reached.

    Args:
        access_token: A valid Strava access token.
        club_id: The numeric or string Strava club ID.
        per_page: Number of activities to request per page (max 200).
        max_pages: Upper bound on pagination to avoid infinite loops.

    Returns:
        A list of activity dictionaries as returned by the Strava API.

    Raises:
        requests.HTTPError: If any API request fails.
    """
    headers = {"Authorization": "Bearer " + access_token}
    all_activities: List[Dict[str, Any]] = []

    for page in range(1, max_pages + 1):
        response = requests.get(
            f"{STRAVA_API_BASE}/clubs/{club_id}/activities",
            headers=headers,
            params={"per_page": per_page, "page": page},
            timeout=10,
        )
        response.raise_for_status()
        activities = response.json()
        if not activities:
            break
        all_activities.extend(activities)
        if len(activities) < per_page:
            break

    return all_activities
