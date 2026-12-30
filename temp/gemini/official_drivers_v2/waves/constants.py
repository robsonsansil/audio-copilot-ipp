"""Constantes do Official Driver Plugin da Waves (Blueprint v2)."""

from typing import Final

from official_driver_framework.constants import (
    DEFAULT_PROTOCOL as _FRAMEWORK_DEFAULT_PROTOCOL,
    DEFAULT_SUPPORTED_PROTOCOLS,
    DEFAULT_TIMEOUT_SECONDS,
    FRAMEWORK_VERSION,
)

MANUFACTURER: Final[str] = "Waves"
PLUGIN_ID: Final[str] = "waves.emotion_lv1"
PLUGIN_NAME: Final[str] = "Waves Official Driver Plugin"
PLUGIN_VERSION: Final[str] = "1.0.0"

DEFAULT_PORT: Final[int | None] = None
DEFAULT_TIMEOUT: Final[float] = DEFAULT_TIMEOUT_SECONDS
DEFAULT_PROTOCOL: Final[str] = _FRAMEWORK_DEFAULT_PROTOCOL
SUPPORTED_PROTOCOLS: Final[tuple[str, ...]] = DEFAULT_SUPPORTED_PROTOCOLS
SUPPORTED_FAMILIES: Final[tuple[str, ...]] = ('eMotion LV1',)
SUPPORTED_MODELS: Final[tuple[str, ...]] = ('LV1', 'eMotion LV1')
FRAMEWORK_CONTRACT_VERSION: Final[int] = 2
WAVES_FRAMEWORK_VERSION: Final[str] = FRAMEWORK_VERSION
