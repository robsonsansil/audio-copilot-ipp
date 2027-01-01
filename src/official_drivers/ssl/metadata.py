"""
Audio Copilot

Official Driver Plugin
Solid State Logic

Plugin metadata.
"""

from dataclasses import dataclass

from official_driver_framework.metadata import OfficialDriverMetadata


@dataclass(frozen=True, slots=True)
class SSLMetadata(OfficialDriverMetadata):
    """
    Metadata oficial do Plugin Solid State Logic.
    """

    plugin_id: str = "ssl"

    plugin_name: str = "Solid State Logic Official Driver Plugin"

    manufacturer: str = "Solid State Logic"

    version: str = "1.0.0"

    supported_families: tuple[str, ...] = (
        "Live Series",
    )

    supported_models: tuple[str, ...] = (
        "Live L100",
        "Live L200",
        "Live L300",
        "Live L350",
        "Live L500",
        "Live L550",
    )


SSL_METADATA = SSLMetadata()


__all__ = [
    "SSLMetadata",
    "SSL_METADATA",
]


