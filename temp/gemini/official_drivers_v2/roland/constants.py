"""Constantes do Official Driver Plugin da Roland (Blueprint v2)."""

from typing import Final

from official_driver_framework.constants import (
    DEFAULT_PROTOCOL as _FRAMEWORK_DEFAULT_PROTOCOL,
    DEFAULT_SUPPORTED_PROTOCOLS,
    DEFAULT_TIMEOUT_SECONDS,
    FRAMEWORK_VERSION,
)

MANUFACTURER: Final[str] = "Roland"
PLUGIN_ID: Final[str] = "roland.vmixing"
PLUGIN_NAME: Final[str] = "Roland Official Driver Plugin"
PLUGIN_VERSION: Final[str] = "1.0.0"

DEFAULT_PORT: Final[int | None] = None
DEFAULT_TIMEOUT: Final[float] = DEFAULT_TIMEOUT_SECONDS
DEFAULT_PROTOCOL: Final[str] = _FRAMEWORK_DEFAULT_PROTOCOL
SUPPORTED_PROTOCOLS: Final[tuple[str, ...]] = DEFAULT_SUPPORTED_PROTOCOLS
SUPPORTED_FAMILIES: Final[tuple[str, ...]] = ('V-Mixing Series',)
SUPPORTED_MODELS: Final[tuple[str, ...]] = ('M-200i', 'M-300', 'M-400', 'M-5000')
FRAMEWORK_CONTRACT_VERSION: Final[int] = 2
ROLAND_FRAMEWORK_VERSION: Final[str] = FRAMEWORK_VERSION
