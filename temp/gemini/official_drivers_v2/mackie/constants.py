"""Constantes do Official Driver Plugin da Mackie (Blueprint v2)."""

from typing import Final

from official_driver_framework.constants import (
    DEFAULT_PROTOCOL as _FRAMEWORK_DEFAULT_PROTOCOL,
    DEFAULT_SUPPORTED_PROTOCOLS,
    DEFAULT_TIMEOUT_SECONDS,
    FRAMEWORK_VERSION,
)

MANUFACTURER: Final[str] = "Mackie"
PLUGIN_ID: Final[str] = "mackie.dl"
PLUGIN_NAME: Final[str] = "Mackie Official Driver Plugin"
PLUGIN_VERSION: Final[str] = "1.0.0"

DEFAULT_PORT: Final[int | None] = None
DEFAULT_TIMEOUT: Final[float] = DEFAULT_TIMEOUT_SECONDS
DEFAULT_PROTOCOL: Final[str] = _FRAMEWORK_DEFAULT_PROTOCOL
SUPPORTED_PROTOCOLS: Final[tuple[str, ...]] = DEFAULT_SUPPORTED_PROTOCOLS
SUPPORTED_FAMILIES: Final[tuple[str, ...]] = ('DL Series',)
SUPPORTED_MODELS: Final[tuple[str, ...]] = ('DL', 'DL16S', 'DL32S')
FRAMEWORK_CONTRACT_VERSION: Final[int] = 2
MACKIE_FRAMEWORK_VERSION: Final[str] = FRAMEWORK_VERSION
