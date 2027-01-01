"""
Audio Copilot

Official Driver Plugin
Mackie

Plugin metadata.
"""

from dataclasses import dataclass

from official_driver_framework.metadata import OfficialDriverMetadata


@dataclass(frozen=True, slots=True)
class MackieMetadata(OfficialDriverMetadata):
    """
    Metadata oficial do Plugin Mackie.
    """

    plugin_id: str = "mackie"

    plugin_name: str = "Mackie Official Driver Plugin"

    manufacturer: str = "Mackie"

    version: str = "1.0.0"

    supported_families: tuple[str, ...] = (
        "DL Series",
        "ProDX Series",
    )

    supported_models: tuple[str, ...] = (
        # DL Series
        "DL16S",
        "DL32S",
        "DL806",
        "DL1608",

        # ProDX Series
        "ProDX4",
        "ProDX8",
    )


MACKIE_METADATA = MackieMetadata()


__all__ = [
    "MackieMetadata",
    "MACKIE_METADATA",
]


