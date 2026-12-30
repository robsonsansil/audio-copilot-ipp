"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Plugin metadata.
"""

from dataclasses import dataclass

from official_driver_framework.metadata import OfficialDriverMetadata


@dataclass(frozen=True, slots=True)
class AllenHeathMetadata(OfficialDriverMetadata):
    """
    Metadata oficial do Plugin Allen & Heath.
    """

    plugin_id: str = "allen_heath"

    plugin_name: str = "Allen & Heath Official Driver Plugin"

    manufacturer: str = "Allen & Heath"

    version: str = "1.0.0"

    supported_families: tuple[str, ...] = (
        "SQ Series",
        "Qu Series",
        "Avantis Series",
        "dLive Series",
        "CQ Series",
    )

    supported_models: tuple[str, ...] = (
        # SQ Series
        "SQ5",
        "SQ6",
        "SQ7",

        # Qu Series
        "Qu16",
        "Qu24",
        "Qu32",
        "QuSB",
        "QuPac",

        # Avantis Series
        "Avantis",
        "Avantis Solo",

        # dLive Series
        "dLive C1500",
        "dLive C2500",
        "dLive C3500",
        "dLive S3000",
        "dLive S5000",
        "dLive S7000",

        # CQ Series
        "CQ12T",
        "CQ18T",
        "CQ20B",
    )


ALLEN_HEATH_METADATA = AllenHeathMetadata()


__all__ = [
    "AllenHeathMetadata",
    "ALLEN_HEATH_METADATA",
]

