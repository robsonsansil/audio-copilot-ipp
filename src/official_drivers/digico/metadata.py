"""
Audio Copilot

Official Driver Plugin
DiGiCo

Plugin metadata.
"""

from dataclasses import dataclass

from official_driver_framework.metadata import OfficialDriverMetadata


@dataclass(frozen=True, slots=True)
class DiGiCoMetadata(OfficialDriverMetadata):
    """
    Metadata oficial do Plugin DiGiCo.
    """

    plugin_id: str = "digico"

    plugin_name: str = "DiGiCo Official Driver Plugin"

    manufacturer: str = "DiGiCo"

    version: str = "1.0.0"

    supported_families: tuple[str, ...] = (
        "Quantum Series",
        "SD Series",
        "S Series",
    )

    supported_models: tuple[str, ...] = (
        # Quantum Series
        "Quantum225",
        "Quantum338",
        "Quantum852",

        # SD Series
        "SD9",
        "SD10",
        "SD11",
        "SD12",
        "SD5",
        "SD7",

        # S Series
        "S21",
        "S31",
    )


DIGICO_METADATA = DiGiCoMetadata()


__all__ = [
    "DiGiCoMetadata",
    "DIGICO_METADATA",
]


