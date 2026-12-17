# CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Level | Setup and input | Expected observation | Evidence |
|---|---|---|---|---|---|
| T-001 | `CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION-R001` | Unit | Every child row. | See each child. |  |
| T-002 | `CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION-R001.1` | Unit | `tests/test_sdk_transport.py::test_package_uses_the_governed_client` | The package imports no `requests` and builds its clients with `create_http_client`. |  |
| T-003 | `CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION-R001.2` | Unit | `tests/test_sdk_transport.py::test_archive_session_takes_trust_from_the_profile` | The session has no verify field and builds its client with the TLS profile. |  |
| T-004 | `CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION-R001.3` | Unit | `tests/test_sdk_transport.py::test_expired_session_refreshes_once` | An expired session logs in once more, and a persistent redirect refuses. |  |
| T-005 | `CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION-R001.4` | Unit | `tests/test_sdk_transport.py::test_dependencies_come_from_the_sdk` | `pyproject.toml` has no `requests` pin and the SDK floor is `0.3.11` or later. |  |

## Adoption of scion-sdk 0.10.0 (`CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION-R002`)

| Requirement | Test | Observation |
|---|---|---|
| `CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION-R002` | `tests/test_scion_sdk_0_10_imports.py::test_every_scion_sdk_import_resolves_on_the_pinned_release` | Every `scion_sdk` import resolves on the pinned release; a removed path fails the test. |

## Row test entries

- `CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION-R003`: `tests/test_scion_sdk_served.py::test_the_installed_scion_sdk_satisfies_every_declared_requirement` — reads every scion-sdk requirement from pyproject.toml, asserts the installed scion-sdk satisfies each, and drives the SDK RefusalError the served refusals ride on.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION-R003` | n/a: the row reads a manifest and the installed distribution, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: an unsatisfied requirement fails the bound test whole | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-ARCHIVEBOX-API-SDK-CENTRALIZATION-R003` (the bound test fails when the installed scion-sdk leaves a declared range) |
