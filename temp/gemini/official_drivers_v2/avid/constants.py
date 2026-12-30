"""Constantes do Official Driver Plugin da Avid (Blueprint v2)."""

from typing import Final

from official_driver_framework.constants import (
    DEFAULT_PROTOCOL as _FRAMEWORK_DEFAULT_PROTOCOL,
    DEFAULT_SUPPORTED_PROTOCOLS,
    DEFAULT_TIMEOUT_SECONDS,
    FRAMEWORK_VERSION,
)

MANUFACTURER: Final[str] = "Avid"
PLUGIN_ID: Final[str] = "avid.venue"
PLUGIN_NAME: Final[str] = "Avid Official Driver Plugin"
PLUGIN_VERSION: Final[str] = "1.0.0"

DEFAULT_PORT: Final[int | None] = None
DEFAULT_TIMEOUT: Final[float] = DEFAULT_TIMEOUT_SECONDS
DEFAULT_PROTOCOL: Final[str] = _FRAMEWORK_DEFAULT_PROTOCOL
SUPPORTED_PROTOCOLS: Final[tuple[str, ...]] = DEFAULT_SUPPORTED_PROTOCOLS
SUPPORTED_FAMILIES: Final[tuple[str, ...]] = ('VENUE Series',)
SUPPORTED_MODELS: Final[tuple[str, ...]] = ('S6L', 'E6L', 'Profile', 'SC48')
FRAMEWORK_CONTRACT_VERSION: Final[int] = 2
AVID_FRAMEWORK_VERSION: Final[str] = FRAMEWORK_VERSION
