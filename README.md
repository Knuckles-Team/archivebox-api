# ArchiveBox

[Pages](https://knuckles-team.github.io/archivebox-api/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=archivebox-api) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/archivebox-api)](https://pypi.org/project/archivebox-api/) [![License](https://img.shields.io/pypi/l/archivebox-api)](LICENSE) [![CI](https://github.com/Knuckles-Team/archivebox-api/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/archivebox-api/actions/workflows/connector.yml)

Save web pages into your ArchiveBox, browse and tag what you have archived, and fetch live pages as readable text.

## What you can ask

- Archive https://example.com/article in ArchiveBox and tell me when it has finished.
- Show me the snapshots tagged 'research' that I saved this month.
- Fetch this page and give me its main text, author and outbound links.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="ArchiveBox tools")`. Arbora serves this connector as the fleet server `archivebox-api`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `archivebox-api`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install archivebox-api
ARCHIVEBOX_BASE_URL=https://archivebox.example.com archivebox-api --transport stdio
```

## Example

Returns the first page of archived snapshots; nothing in ArchiveBox changes.

```python
act(
    op="fleet.call",
    params={
        "server": "archivebox-api",
        "tool": "archivebox_get_snapshots",
        "arguments": {},
    },
)
```

## Tools by purpose

50 tools; 26 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Snapshots | List, read, create, update and delete archived pages, or look up any item by id. | `archivebox_create_snapshot`, `archivebox_delete_snapshot`, `archivebox_patch_snapshot` |
| Archive results | Read, add and update the per-extractor results (PDF, screenshot, text) stored for a snapshot. | `archivebox_create_archiveresult`, `archivebox_patch_archiveresult` |
| Tags | Create, rename, search and delete tags, and add or remove them on snapshots. | `archivebox_add_tag_to_snapshot`, `archivebox_create_tag`, `archivebox_delete_tag`, `archivebox_remove_tag_from_snapshot`, `archivebox_rename_tag` |
| Crawls | Start, follow, update and delete crawls, and read the files a crawl produced. | `archivebox_create_crawl`, `archivebox_delete_crawl`, `archivebox_patch_crawl` |
| Command line actions | Run ArchiveBox's add, search, update, schedule and remove commands. | `archivebox_cli_add`, `archivebox_cli_remove`, `archivebox_cli_schedule`, `archivebox_cli_search`, `archivebox_cli_update` |
| Machines, binaries and personas | Inspect the host and the tools ArchiveBox uses, and read or sync browser personas. | `archivebox_sync_persona` |
| API access | Create or check an API token and open a browser session. | `archivebox_browser_session`, `archivebox_check_api_token`, `archivebox_get_api_token` |
| Live web pages | Fetch a page politely (robots.txt, rate limits) as text, or extract its main content with metadata. | none |
| Knowledge graph | Load snapshots and archive results into the knowledge graph. | `archivebox_ingest_archiveresults`, `archivebox_ingest_snapshots` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `ARCHIVEBOX_BASE_URL` | yes | Address of your ArchiveBox server. |
| `ARCHIVEBOX_TOKEN` | no | API token for your ArchiveBox; set this or a username and password. |
| `ARCHIVEBOX_USERNAME` | no | Username used to obtain a token when no token is set. |
| `ARCHIVEBOX_PASSWORD` | no | Password that goes with the username. |
| `ARCHIVEBOX_EXTRACT_TIMEOUT_S` | no | Seconds to wait when extracting a page. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
