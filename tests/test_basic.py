from unittest.mock import patch

from archivebox_api.api_client import Api


@patch("httpx.Client.get")
def test_api_init(mock_get):
    # The constructor configures auth headers only and performs NO network I/O,
    # so Depends(get_client) can resolve a client without a reachable server.
    api = Api(url="http://localhost", token="test")
    assert api.url == "http://localhost"
    assert api.headers["Authorization"] == "Bearer test"
    assert not mock_get.called


def test_sanitize_secrets_redacts_credentials():
    from archivebox_api.api.api_client_base import _sanitize_secrets

    redacted = _sanitize_secrets("Authorization: Bearer abc123 password=hunter2")
    assert "abc123" not in redacted
    assert "hunter2" not in redacted
    assert "<REDACTED>" in redacted


def test_requests_carry_a_timeout():
    api = Api(url="http://localhost", token="test")
    with patch.object(api._session, "request") as request:
        api._send("GET", "/api/v1/x")
    assert request.call_args.kwargs["timeout"] == api._request_timeout
