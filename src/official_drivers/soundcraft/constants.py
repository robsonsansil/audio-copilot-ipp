"""
Audio Copilot

Official Driver Plugin
Soundcraft

Constantes oficiais do plugin Soundcraft.
"""

from typing import Final

from official_driver_framework.constants import (
    DEFAULT_PORT,
    DEFAULT_PROTOCOL,
    DEFAULT_SUPPORTED_PROTOCOLS,
    DEFAULT_TIMEOUT_SECONDS,
)

# =============================================================================
# Plugin
# =============================================================================

PLUGIN_ID: Final[str] = "soundcraft"

PLUGIN_NAME: Final[str] = "Soundcraft Official Driver Plugin"

MANUFACTURER: Final[str] = "Soundcraft"

PLUGIN_VERSION: Final[str] = "1.0.0"

# =============================================================================
# Rede
# =============================================================================

PROTOCOL: Final[str] = DEFAULT_PROTOCOL

SUPPORTED_PROTOCOLS: Final[tuple[str, ...]] = DEFAULT_SUPPORTED_PROTOCOLS

PORT: Final[int | None] = DEFAULT_PORT

TIMEOUT_SECONDS: Final[float] = DEFAULT_TIMEOUT_SECONDS

# =============================================================================
# Famílias
# =============================================================================

SUPPORTED_FAMILIES: Final[tuple[str, ...]] = (
    "Ui",
    "Vi",
    "Si",
)

# =============================================================================
# Modelos
# =============================================================================

SUPPORTED_MODELS: Final[tuple[str, ...]] = (
    # Ui Series
    "Ui12",
    "Ui16",
    "Ui24",
    "Ui24R",

    # Vi Series
    "Vi1000",
    "Vi2000",
    "Vi3000",
    "Vi5000",
    "Vi7000",

    # Si Series
    "Si Compact",
    "Si Expression",
    "Si Impact",
    "Si Performer",
)

# =============================================================================
# Exports públicos
# =============================================================================

__all__ = [
    "MANUFACTURER",
    "PLUGIN_ID",
    "PLUGIN_NAME",
    "PLUGIN_VERSION",
    "PORT",
    "PROTOCOL",
    "SUPPORTED_FAMILIES",
    "SUPPORTED_MODELS",
    "SUPPORTED_PROTOCOLS",
    "TIMEOUT_SECONDS",
]


