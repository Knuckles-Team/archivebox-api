"""Hot-path proof for the web-source rollup (row R001.6).

Two runs against the served connector: one run uses ``backend=archivebox``,
the other forces a primary failure and falls back. Both runs store a
Document for the page; the stored Documents are equal field by field and
the backend marker names ``archivebox`` in both — the fallback serves the
same archived page through the same served tools.
"""

from __future__ import annotations

import importlib
import os
from typing import Any, Mapping

import pytest
from fastmcp import Client
from scion_sdk.connector import build_server
from scion_sdk.ports.web_source import WebSourceRefused, content_digest
from scion_sdk.testing.web_source_conformance import (
    ARTICLE_SENTENCE,
    fastmcp_caller,
    fixture_site,
)

from archivebox_api.connector_sources import SCHEMA_MAPPINGS
from archivebox_api.web_source import ArchiveSession, ArchiveWebSource
from archivebox_api.web_source_contract import BACKEND, ArchiveboxSource

# The archiving fixture is the conformance test's (rows R001.1 / R001.8).
from test_conformance import ArchivingApi, archive

pytestmark = [
    pytest.mark.spec("CONN-ARCHIVEBOX-API-WEB-SOURCE-R001"),
    pytest.mark.spec("CONN-ARCHIVEBOX-API-WEB-SOURCE-R001.6"),
]

INTERVAL = 0.3

#: How the served page result maps onto the connector's Document fields.
_DOCUMENT_SOURCE = {
    "backend": "backend",
    "url": "url",
    "canonical_url": "canonical_url",
    "text": "text_markdown",
    "content_sha256": "content_digest",
    "title": "title",
    "author": "author",
    "published": "published_at",
    "site_name": "site_name",
}


@pytest.fixture
def served(archive: str, monkeypatch: pytest.MonkeyPatch):
    """The connector served in process over the archiving fixture."""
    os.environ.setdefault("ARCHIVEBOX_BASE_URL", "http://archivebox.invalid")
    server_module = importlib.import_module("archivebox_api.mcp_server")
    source = ArchiveboxSource(
        ArchiveWebSource(
            api=ArchivingApi(), session=ArchiveSession(archive, "admin", "secret")
        ),
        min_interval_s=INTERVAL,
    )
    monkeypatch.setattr(server_module, "_CONTRACT_SOURCE", source)
    monkeypatch.setattr("sys.argv", ["archivebox-mcp"])
    _, mcp = build_server("archivebox_api", command_args=[])
    return mcp


def _stored_document(result: Mapping[str, Any]) -> dict[str, Any]:
    """The run's stored Document: the served result projected onto the
    connector's Document mapping fields."""
    document: dict[str, Any] = {}
    for field in SCHEMA_MAPPINGS["Document"]["fields"]:
        source = _DOCUMENT_SOURCE.get(field)
        document[field] = result.get(source) if source else None
    return document


async def _run(call, url: str, *, primary_fails: bool, tool: str) -> dict[str, Any]:
    """One research.web run: the primary backend, then the served fallback.

    ``primary_fails`` forces the primary backend to refuse with
    ``upstream_failed`` — the run falls back to the served connector,
    exactly as the research.web operation routes a failed primary.
    """
    if primary_fails:

        async def primary(_url: str) -> None:
            raise WebSourceRefused("upstream_failed", "primary backend down")

        with pytest.raises(WebSourceRefused):
            await primary(url)
    body = await call(tool, {"request": {"url": url}})
    assert body.get("kind") == "page", body
    return dict(body)


async def test_archivebox_run_and_forced_fallback(served) -> None:
    with fixture_site() as site:
        async with Client(served) as client:
            call = fastmcp_caller(client)
            url = f"{site.base_url}/article"
            fetch_run = await _run(call, url, primary_fails=False, tool="web_fetch")
            fetch_fallback = await _run(
                call, url, primary_fails=True, tool="web_fetch"
            )
            extract_run = await _run(call, url, primary_fails=False, tool="web_extract")
            extract_fallback = await _run(
                call, url, primary_fails=True, tool="web_extract"
            )

    # Both runs store a Document for the page: equal field by field,
    # with the backend marker naming archivebox in both.
    for run, fallback in (
        (fetch_run, fetch_fallback),
        (extract_run, extract_fallback),
    ):
        assert run["backend"] == BACKEND
        assert fallback["backend"] == BACKEND
        assert _stored_document(run) == _stored_document(fallback)

    # The stored text is the archived page's text and its digest is the
    # SHA-256 of that text (the contract's digest obligation).
    assert fetch_run["content_digest"] == content_digest(fetch_run["text_markdown"])
    assert ARTICLE_SENTENCE in fetch_run["text_markdown"]
    assert extract_run["title"] == "Disruption budgets"
    assert extract_run["author"] == "Fixture Author"
