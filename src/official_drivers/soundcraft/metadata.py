"""
Audio Copilot

Official Driver Plugin
Soundcraft

Plugin metadata.
"""

from official_driver_framework.metadata import (
    OfficialDriverMetadata,
)


SOUNDCRAFT_METADATA = OfficialDriverMetadata(
    plugin_id="soundcraft",
    plugin_name="Soundcraft Official Driver Plugin",
    manufacturer="Soundcraft",
    description=(
        "Official Audio Copilot plugin for "
        "Soundcraft digital consoles."
    ),
    author="Audio Copilot",
    website="https://www.soundcraft.com",
    license="MIT",
    supported_families=(
        "Ui",
        "Vi",
        "Si",
    ),
    supported_models=(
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
    ),
)


__all__ = [
    "SOUNDCRAFT_METADATA",
]

