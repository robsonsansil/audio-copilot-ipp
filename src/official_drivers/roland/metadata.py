"""
Audio Copilot

Official Driver Plugin
Roland

Plugin metadata.
"""

from dataclasses import dataclass

from official_driver_framework.metadata import OfficialDriverMetadata


@dataclass(frozen=True, slots=True)
class RolandMetadata(OfficialDriverMetadata):
    """
    Metadata oficial do Plugin Roland.
    """

    plugin_id: str = "roland"

    plugin_name: str = "Roland Official Driver Plugin"

    manufacturer: str = "Roland"

    version: str = "1.0.0"

    supported_families: tuple[str, ...] = (
        "V-Mixing Series",
        "M Series",
    )

    supported_models: tuple[str, ...] = (
        # V-Mixing Series
        "M-200i",
        "M-300",
        "M-380",
        "M-400",
        "M-480",
        "M-5000",

        # M Series
        "M-48",
    )


ROLAND_METADATA = RolandMetadata()


__all__ = [
    "RolandMetadata",
    "ROLAND_METADATA",
]


