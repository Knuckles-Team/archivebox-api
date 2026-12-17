# CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R002 Declare access contracts for the reads of archivebox-api.
- [x] T003 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R003 One typed tool per ArchiveBox API operation.
- [x] T004 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R004 Tool results carry the upstream body.
- [x] T005 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R005 Selection removal never removes everything.
- [x] T006 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R006 Tool-use contracts and prompt/skill/tool links.
- [x] T007 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R007 Classes roll up to medulla core by subclassing.
- [x] T008 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R008 Research archive skill.
- [x] T009 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R009 Pack extends only the core ontology.
- [ ] T010 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010 Machine roll-up (rollup).
- [ ] T011 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010.1 Class rolls up to the machine class.
- [ ] T012 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010.2 Wiring.
- [ ] T013 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R010.3 Hot-path proof: the pack roll-up reaches the core.
- [ ] T014 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R011.1 Regenerate the client and the served surface from the pinned upstream spec so the 28 measured-unbound operations are served; bound test `tests/test_surface_contracts.py::test_every_upstream_route_is_served` (planned).
- [x] T015 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R012 Declare the anchor edge of the snapshot source on the shared citation contract and bind the tests.
- [ ] T016 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R013 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T017 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R014 Archive administrator agent.
- [ ] T018 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R015 Web Archive Operator agent.
- [ ] T019 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R016 Research Evidence Archivist agent.
- [ ] T020 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R017 The connector declares what it provides to the core.
- [ ] T021 [US1] CONN-ARCHIVEBOX-API-CONNECTOR-CONTENT-R018 Every hand-written tool states its effect: read, write or destructive.
