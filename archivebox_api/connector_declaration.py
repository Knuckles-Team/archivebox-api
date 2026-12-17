"""What ArchiveBox provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Save web pages into your ArchiveBox, browse and tag what you have archived, "
        "and fetch live pages as readable text."
    ),
    asks=(
        "Archive https://example.com/article in ArchiveBox and tell me when it has finished.",
        "Show me the snapshots tagged 'research' that I saved this month.",
        "Fetch this page and give me its main text, author and outbound links.",
    ),
    example=ProfileExample(
        tool="archivebox_get_snapshots",
        arguments={},
        text="Returns the first page of archived snapshots; nothing in ArchiveBox changes.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Snapshots",
            can_do="List, read, create, update and delete archived pages, or look up any item by id.",
            tools=(
                "archivebox_get_snapshot",
                "archivebox_get_snapshots",
                "archivebox_get_snapshots_rss",
                "archivebox_create_snapshot",
                "archivebox_patch_snapshot",
                "archivebox_delete_snapshot",
                "archivebox_get_any",
            ),
        ),
        ProfilePurpose(
            purpose="Archive results",
            can_do="Read, add and update the per-extractor results (PDF, screenshot, text) stored for a snapshot.",
            tools=(
                "archivebox_get_archiveresult",
                "archivebox_get_archiveresults",
                "archivebox_create_archiveresult",
                "archivebox_patch_archiveresult",
            ),
        ),
        ProfilePurpose(
            purpose="Tags",
            can_do="Create, rename, search and delete tags, and add or remove them on snapshots.",
            tools=(
                "archivebox_get_tag",
                "archivebox_get_tags",
                "archivebox_create_tag",
                "archivebox_rename_tag",
                "archivebox_delete_tag",
                "archivebox_search_tags",
                "archivebox_tags_autocomplete",
                "archivebox_get_tag_snapshots_jsonl",
                "archivebox_get_tag_urls",
                "archivebox_add_tag_to_snapshot",
                "archivebox_remove_tag_from_snapshot",
            ),
        ),
        ProfilePurpose(
            purpose="Crawls",
            can_do="Start, follow, update and delete crawls, and read the files a crawl produced.",
            tools=(
                "archivebox_get_crawl",
                "archivebox_get_crawls",
                "archivebox_create_crawl",
                "archivebox_patch_crawl",
                "archivebox_delete_crawl",
                "archivebox_get_crawl_file",
                "archivebox_get_crawl_folder_file",
                "archivebox_get_crawl_subfolder_file",
            ),
        ),
        ProfilePurpose(
            purpose="Command line actions",
            can_do="Run ArchiveBox's add, search, update, schedule and remove commands.",
            tools=("archivebox_cli_*",),
        ),
        ProfilePurpose(
            purpose="Machines, binaries and personas",
            can_do="Inspect the host and the tools ArchiveBox uses, and read or sync browser personas.",
            tools=(
                "archivebox_get_binar*",
                "archivebox_get_current_machine",
                "archivebox_get_machine",
                "archivebox_get_machines",
                "archivebox_get_personas",
                "archivebox_sync_persona",
            ),
        ),
        ProfilePurpose(
            purpose="API access",
            can_do="Create or check an API token and open a browser session.",
            tools=(
                "archivebox_get_api_token",
                "archivebox_check_api_token",
                "archivebox_browser_session",
            ),
        ),
        ProfilePurpose(
            purpose="Live web pages",
            can_do="Fetch a page politely (robots.txt, rate limits) as text, or extract its main content with metadata.",
            tools=("web_fetch", "web_extract"),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load snapshots and archive results into the knowledge graph.",
            tools=("archivebox_ingest_*",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="ARCHIVEBOX_BASE_URL",
            required=True,
            meaning="Address of your ArchiveBox server.",
            example="https://archivebox.example.com",
        ),
        ProfileSetting(
            name="ARCHIVEBOX_TOKEN",
            required=False,
            meaning="API token for your ArchiveBox; set this or a username and password.",
        ),
        ProfileSetting(
            name="ARCHIVEBOX_USERNAME",
            required=False,
            meaning="Username used to obtain a token when no token is set.",
        ),
        ProfileSetting(
            name="ARCHIVEBOX_PASSWORD",
            required=False,
            meaning="Password that goes with the username.",
        ),
        ProfileSetting(
            name="ARCHIVEBOX_EXTRACT_TIMEOUT_S",
            required=False,
            meaning="Seconds to wait when extracting a page.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration(
    title="ArchiveBox",
    profile=PROFILE,
    capabilities=(
        CapabilityClaim(
            id="web.extract",
            tool="web_extract",
            arguments={"url": "request.url"},
            priority=10,
        ),
        CapabilityClaim(id="web", tool="archivebox_cli_search"),
    ),
)
