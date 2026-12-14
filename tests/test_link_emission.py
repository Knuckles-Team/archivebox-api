"""A snapshot record joins the shared citation key (CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012)."""

from __future__ import annotations

from collections.abc import Mapping
from types import SimpleNamespace
from typing import Any

import pytest
from scion_sdk.ingest import ContractSource, load_declaration
from scion_sdk.ingest.source_sync import SourceCheckpointState, SourceSyncRunner
from scion_sdk.links import get_contract, key_node_id, normalize_key

CONTRACT = get_contract("source-citation-link")
SOURCE_ID = "archivebox-snapshots"


class _Session:
    def __init__(self, records: list[dict[str, Any]]) -> None:
        self.records = records

    async def tool_is_read_only(self, name: str) -> bool:
        return True

    async def call_tool(self, name: str, arguments: Mapping[str, Any]) -> Any:
        page = int(arguments.get("page", 1))
        return {"items": self.records if page == 1 else []}


class _Ingest:
    def __init__(self) -> None:
        self.batches: list[Any] = []

    async def submit(self, binding: Any, changes: Any) -> Any:
        self.batches.append(changes)
        return SimpleNamespace(batch_digest=f"digest-{len(self.batches)}")


class _Checkpoints:
    def __init__(self) -> None:
        self.stored: dict[tuple[str, str], tuple[Any, int]] = {}

    async def load(self, connector: str, source_id: str) -> Any:
        return self.stored.get(
            (connector, source_id),
            (SourceCheckpointState(connector=connector, source_id=source_id), 0),
        )

    async def store(self, state: Any, version: int) -> int:
        self.stored[(state.connector, state.source_id)] = (state, version + 1)
        return version + 1


async def _sync(records: list[dict[str, Any]]) -> tuple[Any, Any]:
    declaration = load_declaration("archivebox_api")
    ingest = _Ingest()
    runner = SourceSyncRunner(
        connector="archivebox-mcp",
        server="archivebox-mcp",
        session=_Session(records),
        ingest=ingest,
        checkpoints=_Checkpoints(),
        contract=ContractSource(digest="a" * 64),
    )
    report = await runner.sync(declaration.source(SOURCE_ID), mode="full")
    assert report.state == "completed", report.reason
    return report, ingest.batches[0]


def _record(snapshot_id: str, url: str) -> dict[str, Any]:
    return {
        "id": snapshot_id,
        "url": url,
        "title": "Example",
        "modified_at": f"2026-01-0{snapshot_id[-1]}",
    }


@pytest.mark.spec("CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012")
def test_the_snapshot_source_declares_the_anchor_edge() -> None:
    spec = load_declaration("archivebox_api").source(SOURCE_ID)
    (edge,) = spec.edges
    assert (edge.contract, edge.role, edge.relationship, edge.target_field) == (
        "source-citation-link",
        "anchor",
        "hasLinkKey",
        "url",
    )


@pytest.mark.spec("CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012")
async def test_a_snapshot_carries_the_normalized_citation_key() -> None:
    records = [
        _record("snap-1", "HTTPS://Example.COM:443/Post/?utm_source=x#top"),
        _record("snap-2", "https://example.com/Post"),
    ]
    report, changes = await _sync(records)
    key = normalize_key(CONTRACT, "https://example.com/Post")
    node = key_node_id(CONTRACT, key)
    # Case, default port, fragment and tracking parameters fold to one key.
    assert normalize_key(CONTRACT, records[0]["url"]) == key
    keys = [e for e in changes.entities if e.node_type == "LinkKey"]
    assert [e.id for e in keys] == [node]
    assert keys[0].properties == {"contract": "source-citation-link", "key": key}
    assert {
        (r.source.id, r.relationship, r.target) for r in changes.relationships
    } >= {("snap-1", "hasLinkKey", node), ("snap-2", "hasLinkKey", node)}
    assert report.link_refusals == 0


@pytest.mark.spec("CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012")
async def test_an_unusable_url_refuses_one_edge_not_the_run() -> None:
    report, changes = await _sync(
        [_record("snap-1", "https://example.com/a"), _record("snap-2", "not a url")]
    )
    assert report.state == "completed"
    assert report.link_refusals == 1
    (sample,) = report.link_refusal_samples
    assert (sample.record_id, sample.code, sample.contract) == (
        "snap-2",
        "LINK_KEY_INVALID",
        "source-citation-link",
    )
    linked = {r.source.id for r in changes.relationships if r.relationship == "hasLinkKey"}
    assert linked == {"snap-1"}
    assert {e.id for e in changes.entities if e.node_type == "WebSnapshot"} >= {
        "snap-1",
        "snap-2",
    }
