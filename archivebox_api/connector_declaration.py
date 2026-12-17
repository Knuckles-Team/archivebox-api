"""What ArchiveBox provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
)

DECLARATION = ConnectorDeclaration(
    title="ArchiveBox",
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
