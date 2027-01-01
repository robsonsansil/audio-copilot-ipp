"""
Audio Copilot

Official Driver Plugin
Behringer

Plugin metadata.
"""

from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True, slots=True)
class BehringerMetadata:
    """
    Metadata do Plugin Oficial Behringer.
    """

    plugin_id: str = "behringer"

    manufacturer: str = "Behringer"

    plugin_name: str = "Behringer Official Driver Plugin"

    version: str = "1.0.0"

    framework_version: str = "1.0.0"

    description: str = (
        "Official Audio Copilot plugin for Behringer digital consoles."
    )

    website: str = "https://www.behringer.com"

    author: str = "Audio Copilot"

    license: str = "MIT"

    supported_families: Tuple[str, ...] = (
        "X32",
    )

    supported_models: Tuple[str, ...] = (
        "X32",
        "X32 Compact",
        "X32 Producer",
        "X32 Rack",
        "X32 Core",
    )

    official: bool = True

    enabled: bool = True


BEHRINGER_METADATA = BehringerMetadata()
