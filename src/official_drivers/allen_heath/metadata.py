"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Plugin metadata.
"""

from official_driver_framework.metadata import (
    OfficialDriverMetadata,
)


ALLEN_HEATH_METADATA = OfficialDriverMetadata(
    plugin_id="allen_heath",
    plugin_name="Allen & Heath Official Driver Plugin",
    manufacturer="Allen & Heath",
    description=(
        "Official Audio Copilot plugin for "
        "Allen & Heath digital consoles."
    ),
    website="https://www.allen-heath.com",
    author="Audio Copilot",
    license="MIT",
    supported_families=(
        "SQ Series",
        "Qu Series",
        "Avantis Series",
        "dLive Series",
        "CQ Series",
    ),
    supported_models=(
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
    ),
)


__all__ = [
    "ALLEN_HEATH_METADATA",
]

