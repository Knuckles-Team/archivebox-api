"""CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010: the archive worker rolls up to the machine class."""

from __future__ import annotations

from pathlib import Path

import pytest

rdflib = pytest.importorskip("rdflib")
CORE = "https://knuckles-team.github.io/ontology/core#"
PACK = "https://knuckles-team.github.io/ontology/connector/archivebox#"
ONTOLOGY = Path(__file__).resolve().parents[1] / "archivebox_api" / "ontology" / "archivebox.ttl"


def _graph() -> rdflib.Graph:
    graph = rdflib.Graph()
    graph.parse(ONTOLOGY)
    return graph


def _worker(graph: rdflib.Graph) -> rdflib.URIRef:
    return next(s for s in graph.subjects(rdflib.RDF.type, rdflib.OWL.Class) if str(s).endswith("#ArchiveWorker"))


@pytest.mark.spec("CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010.1")
def test_archive_worker_rolls_up_to_machine() -> None:
    graph = _graph()
    parents = {str(o) for o in graph.objects(_worker(graph), rdflib.RDFS.subClassOf)}
    assert parents == {CORE + "Machine"}


@pytest.mark.spec("CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010.2")
def test_roll_up_is_wired_into_the_pack() -> None:
    from importlib import resources

    packaged = resources.files("archivebox_api") / "ontology" / "archivebox.ttl"
    assert packaged.read_text(encoding="utf-8") == ONTOLOGY.read_text(encoding="utf-8")
    assert "core:InfrastructureHost" not in ONTOLOGY.read_text(encoding="utf-8")


@pytest.mark.spec("CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010")
@pytest.mark.spec("CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010.3")
def test_pack_class_reaches_the_core_machine() -> None:
    graph = _graph()
    seen: set[rdflib.URIRef] = set()
    frontier = [_worker(graph)]
    while frontier:
        node = frontier.pop()
        if node in seen:
            continue
        seen.add(node)
        frontier.extend(o for o in graph.objects(node, rdflib.RDFS.subClassOf) if isinstance(o, rdflib.URIRef))
    assert rdflib.URIRef(CORE + "Machine") in seen
