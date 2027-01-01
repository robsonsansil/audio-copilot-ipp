"""
Audio Copilot

Official Driver Plugin
Duonn

Plugin metadata.
"""

from dataclasses import dataclass

from official_driver_framework.metadata import OfficialDriverMetadata


@dataclass(frozen=True, slots=True)
class DuonnMetadata(OfficialDriverMetadata):
    """
    Metadata oficial do Plugin Duonn.
    """

    plugin_id: str = "duonn"

    plugin_name: str = "Duonn Official Driver Plugin"

    manufacturer: str = "Duonn"

    version: str = "1.0.0"

    supported_families: tuple[str, ...] = (
        "Atrium Series",
        "DM Series",
        "Axios Series",
    )

    supported_models: tuple[str, ...] = (
        # Atrium Series
        "Atrium-8",
        "Atrium-16",
        "Atrium-24",

        # DM Series
        "DM16",
        "DM24",
        "DM32",

        # Axios Series
        "Axios16",
        "Axios24",
        "Axios32",
    )


DUONN_METADATA = DuonnMetadata()


__all__ = [
    "DuonnMetadata",
    "DUONN_METADATA",
]


