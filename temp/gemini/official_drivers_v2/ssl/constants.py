"""Constantes do Official Driver Plugin da SSL (Blueprint v2)."""

from typing import Final

from official_driver_framework.constants import (
    DEFAULT_PROTOCOL as _FRAMEWORK_DEFAULT_PROTOCOL,
    DEFAULT_SUPPORTED_PROTOCOLS,
    DEFAULT_TIMEOUT_SECONDS,
    FRAMEWORK_VERSION,
)

MANUFACTURER: Final[str] = "SSL"
PLUGIN_ID: Final[str] = "ssl.live"
PLUGIN_NAME: Final[str] = "SSL Official Driver Plugin"
PLUGIN_VERSION: Final[str] = "1.0.0"

DEFAULT_PORT: Final[int | None] = None
DEFAULT_TIMEOUT: Final[float] = DEFAULT_TIMEOUT_SECONDS
DEFAULT_PROTOCOL: Final[str] = _FRAMEWORK_DEFAULT_PROTOCOL
SUPPORTED_PROTOCOLS: Final[tuple[str, ...]] = DEFAULT_SUPPORTED_PROTOCOLS
SUPPORTED_FAMILIES: Final[tuple[str, ...]] = ('Live Series',)
SUPPORTED_MODELS: Final[tuple[str, ...]] = ('L100', 'L200', 'L300', 'L550', 'L650')
FRAMEWORK_CONTRACT_VERSION: Final[int] = 2
SSL_FRAMEWORK_VERSION: Final[str] = FRAMEWORK_VERSION
