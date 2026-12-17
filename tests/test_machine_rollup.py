"""Machine roll-up proofs for the archive worker class (rows R010 to R010.3).

The archive worker class rolls up to ``core:Machine``: the pack TTL carries
the subclass edge, the connector pack loads that TTL at startup (the served
surface carries it as an ontology resource), and the loaded pack graph
reaches the core class by a subclass path. The engine declares the core
class itself — the pack never imports the engine ontology — so the path
check ends at the core IRI the engine owns.
"""

from __future__ import annotations

import asyncio
import importlib
import os
from pathlib import Path

import pytest
import pyoxigraph as ox
from fastmcp import Client
from scion_sdk.connector import build_server

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "archivebox_api"
CONNECTOR_NS = "https://knuckles-team.github.io/ontology/connector/archivebox#"
CORE_NS = "https://knuckles-team.github.io/ontology/core#"
RDFS_SUB = ox.NamedNode("http://www.w3.org/2000/01/rdf-schema#subClassOf")
SERVED_TTL = "ontology://archivebox-mcp/archivebox.ttl"


def _load(*names: str) -> ox.Store:
    store = ox.Store()
    for name in names:
        store.load(path=str(PKG / "ontology" / name), format=ox.RdfFormat.TURTLE)
    return store


def _parents(store: ox.Store, term: str) -> set[str]:
    node = ox.NamedNode(CONNECTOR_NS + term)
    return {
        quad.object.value
        for quad in store.quads_for_pattern(node, RDFS_SUB, None)
    }


@pytest.mark.spec("CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010.1")
def test_archive_worker_rolls_up_to_machine():
    """:ArchiveWorker is a core:Machine and a core:ConfigurationItem (R010.1).

    The configuration item parent roots the class in the 3.3.5 engine
    catalog, which does not declare the machine class yet.
    """
    parents = _parents(_load("archivebox.ttl"), "ArchiveWorker")
    assert parents == {
        CORE_NS + "Machine",
        CORE_NS + "ConfigurationItem",
    }


@pytest.mark.spec("CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010.2")
def test_roll_up_is_wired_into_the_pack():
    """The pack loads the roll-up at startup (row R010.2).

    The production caller of the roll-up is the ontology the connector
    pack loads: the served surface carries ``archivebox.ttl`` as an
    ontology resource, and reading that resource through the served
    surface shows the machine edge — the wiring runs from the served
    pack, not just from the file on disk.
    """
    os.environ.setdefault("ARCHIVEBOX_BASE_URL", "http://archivebox.invalid")
    importlib.import_module("archivebox_api.mcp_server")
    _, mcp = build_server("archivebox_api", command_args=[])

    async def served_text() -> str:
        async with Client(mcp) as client:
            resources = await client.list_resources()
            assert SERVED_TTL in {str(r.uri) for r in resources}
            contents = await client.read_resource(SERVED_TTL)
            return "".join(
                getattr(item, "text", "") or "" for item in contents
            )

    text = asyncio.run(served_text())
    store = ox.Store()
    store.load(input=text.encode(), format=ox.RdfFormat.TURTLE)
    assert CORE_NS + "Machine" in _parents(store, "ArchiveWorker")


@pytest.mark.spec("CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010.3")
@pytest.mark.spec("CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010")
def test_pack_class_reaches_the_core_machine():
    """The loaded pack reaches the core class by a subclass path (R010.3).

    The ontology roll-up check loads the pack and follows ``rdfs:subClassOf``
    edges from :ArchiveWorker: a finite path must reach ``core:Machine``,
    the class the engine declares. The pack never imports the engine
    ontology, so the path's last edge is the connector's own declaration
    and the terminus is the core IRI.
    """
    store = _load("archivebox.ttl", "pack.ttl")
    target = CORE_NS + "Machine"
    start = CONNECTOR_NS + "ArchiveWorker"

    queue: list[list[str]] = [[start]]
    seen = {start}
    path: list[str] | None = None
    while queue and path is None:
        walk = queue.pop(0)
        term = walk[-1]
        local = (
            term[len(CONNECTOR_NS) :]
            if term.startswith(CONNECTOR_NS)
            else None
        )
        for parent in sorted(_parents(store, local) if local else set()):
            if parent == target:
                path = walk + [parent]
                break
            if parent.startswith(CONNECTOR_NS) and parent not in seen:
                seen.add(parent)
                queue.append(walk + [parent])

    assert path == [start, target]
    assert CORE_NS + "ConfigurationItem" in _parents(store, "ArchiveWorker")
