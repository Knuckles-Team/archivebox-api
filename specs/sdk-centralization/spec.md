# CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION — Capabilities through the SDK

Part: conn.knowledge.archivebox-api — archivebox-api

Owner: .. Cross-repo IDs: `SCION-CENTRALIZED-CAPABILITIES-R001`, `SCION-CENTRALIZED-CAPABILITIES-R003`, `SCION-CENTRALIZED-CAPABILITIES-R008`, `SCION-CENTRALIZED-CAPABILITIES-R040`.

Extends: [SCION-CENTRALIZED-CAPABILITIES](https://github.com/Knuckles-Team/scion-sdk/blob/main/specs/centralized-capabilities/spec.md)

## Purpose and user stories

The connector must reach ArchiveBox through the SDK. The SDK owns the governed HTTP client, retry, TLS profiles and optional dependencies.

An operator points the connector at ArchiveBox. Transport security and retries come from the SDK, not from connector code.

## Why a new spec

The search covered `specs/` of this repository and the SDK centralized-capabilities spec. This repository had no spec for these capabilities. The SDK owns them. This spec states how this connector uses them.

## Scope and interfaces

In scope: the connector's HTTP client, retry handling, TLS handling and dependency pins.

Out of scope: the tool surface, which stays one tool per API operation, and the SDK modules themselves.

## User Scenarios & Testing

### User Story 1 - Capabilities through the SDK (Priority: P1)

The connector must reach ArchiveBox through the SDK. The SDK owns the governed HTTP client, retry, TLS profiles and optional dependencies.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION-R001` (capabilities come from the sdk (rollup)) is exercised, **Then** see each child.

### Edge Cases

- If `CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION-R001` is not met, its proving test fails: capabilities come from the sdk (rollup).

## Requirements

- **FR-001**: Capabilities come from the SDK (rollup). Rows: `CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION-R001`.

## Success Criteria

- **SC-001**: See each child. Rows: `CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION-R001`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Cross-connector use cases

The snapshot classes join with the classes other fleet connectors serve through the shared citation key `url:{digest}` of the `source-citation-link` contract.

### CQ-1 Which archived snapshot holds the page a search result points at?

- Join keys: the SHA-256 of the canonical page URL; web-search connectors (lucerna-mcp, pulselink-mcp) serve SearchResult and webarchiver serves WebCapture
- OWL: WebSnapshot hasLinkKey LinkKey; SearchResult citesCapture LinkKey; core:citesCapture is derived over the shared key node
- SHACL: every WebSnapshot with a URL carries exactly one hasLinkKey whose key matches url:<64 hex digits>
- UQL: SELECT ?r ?s WHERE { ?r core:citesCapture ?s . ?s a core:WebSnapshot }

### CQ-2 Is a page that a genealogy source cites already archived?

- Join keys: the SHA-256 of the canonical source URL; gramps-mcp serves Source, webarchiver serves WebCapture
- OWL: Source citesCapture LinkKey; WebSnapshot hasLinkKey LinkKey; core:citesCapture
- SHACL: a cited URL names at most one key node; the key has the contract and key properties
- UQL: SELECT ?c ?s WHERE { ?c core:citesCapture ?s . ?s a core:WebSnapshot }

### CQ-3 Which pages are held by both an archive snapshot and a rendered capture?

- Join keys: the SHA-256 of the canonical page URL; webarchiver serves RenderedWebPage and FetchedWebPage, lucerna-mcp serves SearchResult
- OWL: WebSnapshot hasLinkKey LinkKey; RenderedWebPage hasLinkKey LinkKey
- SHACL: both anchors reach the same linkkey node id for one canonical URL
- UQL: SELECT ?a ?b WHERE { ?a core:hasLinkKey ?k . ?b core:hasLinkKey ?k . ?a a core:WebSnapshot . ?b a core:WebCapture }

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
