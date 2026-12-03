from typing import Any

import httpx
from pydantic import ValidationError
from scion_sdk.exceptions import (
    ParameterError,
    require_auth,
)

from archivebox_api.api.api_client_base import BaseApiClient, _sanitize_secrets


class Api(BaseApiClient):
    def get_api_token(
        self, username: str | None = None, password: str | None = None
    ) -> httpx.Response:
        """
        Generate an API token for a given username & password

        Args:
            username: The username for authentication.
            password: The password for authentication.

        Returns:
            Response: The response object from the POST request.

        Raises:
            ParameterError: If the provided parameters are invalid.
        """
        try:
            data: dict[str, Any] = {}
            if username is not None:
                data["username"] = username
            if password is not None:
                data["password"] = password
            response = self._session.post(
                url=f"{self.url}/api/v1/auth/get_api_token",
                json=data,
                headers={"Content-Type": "application/json"},
            )
        except ValidationError as e:
            raise ParameterError(
                _sanitize_secrets(f"Invalid parameters: {e.errors()}")
            ) from e
        return response

    def check_api_token(self, token: str) -> httpx.Response:
        """
        Validate an API token to make sure it's valid and non-expired

        Args:
            token: The API token to validate.

        Returns:
            Response: The response object from the POST request.

        Raises:
            ParameterError: If the provided parameters are invalid.
        """
        try:
            response = self._session.post(
                url=f"{self.url}/api/v1/auth/check_api_token",
                json={"token": token},
                headers={"Content-Type": "application/json"},
            )
        except ValidationError as e:
            raise ParameterError(
                _sanitize_secrets(f"Invalid parameters: {e.errors()}")
            ) from e
        return response

    @require_auth
    def browser_session(self) -> httpx.Response:
        """POST /api/v1/auth/browser_session

        Exchange an administrator API key for a normal browser session (the
        response sets the session cookie used by the web UI and file views).
        """
        return self._send("POST", "/api/v1/auth/browser_session", json={})
