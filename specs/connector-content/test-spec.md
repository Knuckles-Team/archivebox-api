# CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R002` | `tests/test_surface_contracts.py::test_access_contracts_route_each_class_to_a_served_read_tool` | The row's acceptance holds. |
| T-003 | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R003` | `tests/test_surface_contracts.py::test_one_typed_tool_per_upstream_operation` | The row's acceptance holds. |
| T-004 | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R004` | `tests/test_surface_contracts.py::test_results_carry_the_upstream_body` | The row's acceptance holds. |
| T-005 | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R005` | `tests/test_surface_contracts.py::test_cli_remove_refuses_an_empty_selection` | The row's acceptance holds. |
| T-006 | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R006` | `tests/test_surface_contracts.py::test_pack_contracts_cover_tools_skills_and_prompts` | The row's acceptance holds. |
| T-007 | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R007` | `tests/test_surface_contracts.py::test_classes_roll_up_by_subclass_and_never_import_core` | The row's acceptance holds. |
| T-008 | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R008` | `tests/test_surface_contracts.py::test_research_archive_skill_is_served` | The row's acceptance holds. |
| T-009 | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R009` | `tests/test_pack_extends_core.py` | No core term is redeclared and no retired IRI base remains. |

## Machine roll-up proofs

- `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010`: `tests/test_machine_rollup.py::test_pack_class_reaches_the_core_machine` (planned; the owning change adds the test)
- `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010.1`: `tests/test_machine_rollup.py::test_archive_worker_rolls_up_to_machine` (planned; the owning change adds the test)
- `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010.2`: `tests/test_machine_rollup.py::test_roll_up_is_wired_into_the_pack` (planned; the owning change adds the test)
- `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010.3`: `tests/test_machine_rollup.py::test_pack_class_reaches_the_core_machine` (planned; the owning change adds the test)

## Row test entries

- `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R011.1`: `tests/test_surface_contracts.py::test_every_upstream_route_is_served` (planned; the regenerating change adds the test): the client `(verb, path)` set equals the pinned upstream route-table set, each served listed operation tool carries its contract, link and location, and a second generation pass is byte-identical to the committed surface.


## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R011.1` | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R003` (an operation outside the documented set is refused by the existing surface-contract vectors until the regeneration lands) | n/a: the generation input is the pinned upstream spec; a missing spec refuses the generation before any surface changes | n/a: regeneration is a single build-time pass, no runtime state | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R011.1` (a partially regenerated surface is never committed; the pass is all-or-nothing and the suite must stay green) | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R011.1` (regeneration is deterministic: same input spec, byte-identical output) | n/a: no runtime limit; the generation budget is set by the builder, not the served surface | n/a: the tool surface is the boundary; upstream auth stays with the existing token tools | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R011.1` (a regeneration against a new upstream spec version re-points the pinned spec and re-proves the row) |
