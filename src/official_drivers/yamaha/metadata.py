"""
Audio Copilot

Official Driver Plugin
Yamaha

Plugin metadata.
"""

from dataclasses import dataclass

from official_driver_framework.metadata import OfficialDriverMetadata


@dataclass(frozen=True, slots=True)
class YamahaMetadata(OfficialDriverMetadata):
    """
    Metadata oficial do Plugin Yamaha.
    """

    plugin_id: str = "yamaha"

    plugin_name: str = "Yamaha Official Driver Plugin"

    manufacturer: str = "Yamaha"

    version: str = "1.0.0"

    supported_families: tuple[str, ...] = (
        "DM Series",
        "CL Series",
        "QL Series",
        "TF Series",
        "RIVAGE PM Series",
    )

    supported_models: tuple[str, ...] = (
        # DM Series
        "DM3",
        "DM3 Standard",
        "DM3-D",
        "DM7",
        "DM7 Compact",

        # CL Series
        "CL1",
        "CL3",
        "CL5",

        # QL Series
        "QL1",
        "QL5",

        # TF Series
        "TF1",
        "TF3",
        "TF5",
        "TF-Rack",

        # RIVAGE PM Series
        "PM3",
        "PM5",
        "PM7",
        "PM10",
    )

    supported_protocols: tuple[str, ...] = (
        "Yamaha Console Protocol",
    )


YAMAHA_METADATA = YamahaMetadata()


__all__ = [
    "YamahaMetadata",
    "YAMAHA_METADATA",
]


