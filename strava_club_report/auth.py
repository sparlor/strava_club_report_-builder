"""Strava API authentication using OAuth2 with refresh token flow."""

import requests

STRAVA_TOKEN_URL = "https://www.strava.com/oauth/token"


def get_access_token(client_id: str, client_secret: str, refresh_token: str) -> str:
    """Exchange a refresh token for a new access token.

    Args:
        client_id: Strava application client ID.
        client_secret: Strava application client secret.
        refresh_token: A valid Strava refresh token.

    Returns:
        A short-lived Strava access token.

    Raises:
        ValueError: If the token response does not contain an access token.
        requests.HTTPError: If the token request fails.
    """
    response = requests.post(
        STRAVA_TOKEN_URL,
        data={
            "client_id": client_id,
            "client_secret": client_secret,
            "refresh_token": refresh_token,
            "grant_type": "refresh_token",
        },
        timeout=10,
    )
    response.raise_for_status()
    token_data = response.json()
    access_token = token_data.get("access_token")
    if not access_token:
        raise ValueError(f"No access_token in response: {token_data}")
    return access_token
