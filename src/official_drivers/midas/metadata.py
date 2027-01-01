"""
Audio Copilot

Official Driver Plugin
Midas

Plugin metadata.
"""

from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True, slots=True)
class MidasMetadata:
    """
    Metadata do Plugin Oficial Midas.
    """

    plugin_id: str = "midas"

    manufacturer: str = "Midas"

    plugin_name: str = "Midas Official Driver Plugin"

    version: str = "1.0.0"

    framework_version: str = "1.0.0"

    contract_version: int = 1

    description: str = (
        "Official Audio Copilot plugin for Midas digital consoles."
    )

    website: str = "https://www.midasconsoles.com"

    author: str = "Audio Copilot"

    license: str = "MIT"

    supported_families: Tuple[str, ...] = (
        "M32",
        "Heritage",
    )

    supported_models: Tuple[str, ...] = (
        "M32",
        "M32R",
        "M32C",
        "Heritage-D",
        "Heritage 3000",
    )

    official: bool = True

    enabled: bool = True


MIDAS_METADATA = MidasMetadata()
