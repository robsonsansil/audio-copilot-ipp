"""
Audio Copilot

Official Driver Plugin
Waves

Plugin metadata.
"""

from dataclasses import dataclass

from official_driver_framework.metadata import OfficialDriverMetadata


@dataclass(frozen=True, slots=True)
class WavesMetadata(OfficialDriverMetadata):
    """
    Metadata oficial do Plugin Waves.
    """

    plugin_id: str = "waves"

    plugin_name: str = "Waves Official Driver Plugin"

    manufacturer: str = "Waves"

    version: str = "1.0.0"

    supported_families: tuple[str, ...] = (
        "eMotion LV1 Series",
    )

    supported_models: tuple[str, ...] = (
        "eMotion LV1",
        "eMotion LV1 Classic",
    )


WAVES_METADATA = WavesMetadata()


__all__ = [
    "WavesMetadata",
    "WAVES_METADATA",
]


