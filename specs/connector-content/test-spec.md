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
| T-010 | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R014` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-011 | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R014` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-012 | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R014` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-013 | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R014` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-014 | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R015` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-015 | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R015` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |

## Machine roll-up proofs

- `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010`: `tests/test_machine_rollup.py::test_pack_class_reaches_the_core_machine` (planned; the owning change adds the test)
- `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010.1`: `tests/test_machine_rollup.py::test_archive_worker_rolls_up_to_machine` (planned; the owning change adds the test)
- `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010.2`: `tests/test_machine_rollup.py::test_roll_up_is_wired_into_the_pack` (planned; the owning change adds the test)
- `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010.3`: `tests/test_machine_rollup.py::test_pack_class_reaches_the_core_machine` (planned; the owning change adds the test)

## Row test entries

- `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R014`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R015`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R011.1`: `tests/test_surface_contracts.py::test_every_upstream_route_is_served` (planned; the regenerating change adds the test): the client `(verb, path)` set equals the pinned upstream route-table set, each served listed operation tool carries its contract, link and location, and a second generation pass is byte-identical to the committed surface.
- `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012`: `tests/test_link_emission.py::test_a_snapshot_carries_the_normalized_citation_key` (the emitted record carries the anchor edge with the contract, and URL variants fold to one key through the contract's normalizer), `tests/test_link_emission.py::test_an_unusable_url_refuses_one_edge_not_the_run` (a record with an unusable key yields a counted per-edge refusal and the run completes) and `tests/test_link_emission.py::test_the_snapshot_source_declares_the_anchor_edge`., `tests/test_served_declaration.py::test_the_served_declaration_carries_the_declared_edges`
- `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R013`: `tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical` (planned): the served surface reads byte-identical through the declaration module alone and through the aggregator's reachable modules.


## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R011.1` | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R003` (an operation outside the documented set is refused by the existing surface-contract vectors until the regeneration lands) | n/a: the generation input is the pinned upstream spec; a missing spec refuses the generation before any surface changes | n/a: regeneration is a single build-time pass, no runtime state | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R011.1` (a partially regenerated surface is never committed; the pass is all-or-nothing and the suite must stay green) | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R011.1` (regeneration is deterministic: same input spec, byte-identical output) | n/a: no runtime limit; the generation budget is set by the builder, not the served surface | n/a: the tool surface is the boundary; upstream auth stays with the existing token tools | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R011.1` (a regeneration against a new upstream spec version re-points the pinned spec and re-proves the row) |
| `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012` | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012` (a URL that is no http(s) URL refuses that one edge with LINK_KEY_INVALID; the run completes) | n/a: the key function ships in the pinned scion-sdk | n/a: the key is a pure function of the record's URL | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012` (a refused key leaves the snapshot and its other edges in the batch) | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012` (the key node id is a function of the contract and the normalized key, so a replay mints the same node) | n/a: the key is computed in process, no I/O | n/a: the edge reads a field of the record the read tool already returned | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012` (the floor moves to scion-sdk 0.17, which carries the contract) |
| `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R013` | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R013` (a malformed aggregator re-export refuses at the reader, naming the module and the line). | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R013` (the reader follows the aggregator's in-package imports; without the reachable modules it reads nothing rather than a partial surface). | n/a: the audit reads the package offline and holds no shared state. | n/a: the audit reads every reachable module in one run and reports all gaps at once. | n/a: the read is deterministic over the package content. | n/a: the read sets no limit and walks the package only. | n/a: the audit reads the package and holds no credentials. | n/a: the re-export is a module shape inside the package; a rollback restores the single-module declaration file. |
| `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R014` | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R014` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R015` | `CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R015` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
