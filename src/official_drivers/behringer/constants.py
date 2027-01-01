"""
Audio Copilot

Official Driver Plugin
Behringer

Constantes oficiais do plugin Behringer.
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

PLUGIN_ID: Final[str] = "behringer"

PLUGIN_NAME: Final[str] = "Behringer Official Driver Plugin"

MANUFACTURER: Final[str] = "Behringer"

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
    "X32",
)

# =============================================================================
# Modelos
# =============================================================================

SUPPORTED_MODELS: Final[tuple[str, ...]] = (
    "X32",
    "X32 Compact",
    "X32 Producer",
    "X32 Rack",
    "X32 Core",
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


