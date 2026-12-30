"""
Audio Copilot

Official Driver Plugin
Soundcraft

Plugin metadata.
"""

from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True, slots=True)
class SoundcraftMetadata:
    """
    Metadata do Plugin Oficial Soundcraft.
    """

    plugin_id: str = "soundcraft"

    manufacturer: str = "Soundcraft"

    plugin_name: str = "Soundcraft Official Driver Plugin"

    version: str = "1.0.0"

    framework_version: str = "1.0.0"

    contract_version: int = 1

    description: str = (
        "Official Audio Copilot plugin for Soundcraft digital consoles."
    )

    website: str = "https://www.soundcraft.com"

    author: str = "Audio Copilot"

    license: str = "MIT"

    supported_families: Tuple[str, ...] = (
        "Ui",
        "Vi",
        "Si",
    )

    supported_models: Tuple[str, ...] = (
        # Ui Series
        "Ui12",
        "Ui16",
        "Ui24",
        "Ui24R",

        # Vi Series
        "Vi1000",
        "Vi2000",
        "Vi3000",
        "Vi5000",
        "Vi7000",

        # Si Series
        "Si Expression",
        "Si Performer",
        "Si Impact",
        "Si Compact",
    )

    official: bool = True

    enabled: bool = True


SOUNDCRAFT_METADATA = SoundcraftMetadata()