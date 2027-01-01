"""
Audio Copilot

Official Driver Plugin
Avid

Plugin metadata.
"""

from dataclasses import dataclass

from official_driver_framework.metadata import OfficialDriverMetadata


@dataclass(frozen=True, slots=True)
class AvidMetadata(OfficialDriverMetadata):
    """
    Metadata oficial do Plugin Avid.
    """

    plugin_id: str = "avid"

    plugin_name: str = "Avid Official Driver Plugin"

    manufacturer: str = "Avid"

    version: str = "1.0.0"

    supported_families: tuple[str, ...] = (
        "VENUE Series",
    )

    supported_models: tuple[str, ...] = (
        "S6L-16C",
        "S6L-24C",
        "S6L-24D",
        "S6L-32D",
        "S6L-48D",
        "S6L-64D",
        "S6L-16D",
        "Profile",
        "Mix Rack",
        "SC48",
    )


AVID_METADATA = AvidMetadata()


__all__ = [
    "AvidMetadata",
    "AVID_METADATA",
]


