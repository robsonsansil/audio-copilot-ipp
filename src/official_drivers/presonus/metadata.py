"""
Audio Copilot

Official Driver Plugin
PreSonus

Plugin metadata.
"""

from dataclasses import dataclass

from official_driver_framework.metadata import OfficialDriverMetadata


@dataclass(frozen=True, slots=True)
class PreSonusMetadata(OfficialDriverMetadata):
    """
    Metadata oficial do Plugin PreSonus.
    """

    plugin_id: str = "presonus"

    plugin_name: str = "PreSonus Official Driver Plugin"

    manufacturer: str = "PreSonus"

    version: str = "1.0.0"

    supported_families: tuple[str, ...] = (
        "StudioLive Series",
    )

    supported_models: tuple[str, ...] = (
        # StudioLive Series III
        "StudioLive 16",
        "StudioLive 24",
        "StudioLive 32",
        "StudioLive 16R",
        "StudioLive 24R",
        "StudioLive 32R",

        # StudioLive AI
        "StudioLive AI 16.4.2",
        "StudioLive AI 24.4.2",
        "StudioLive AI 32.4.2",
    )


PRESONUS_METADATA = PreSonusMetadata()


__all__ = [
    "PreSonusMetadata",
    "PRESONUS_METADATA",
]


