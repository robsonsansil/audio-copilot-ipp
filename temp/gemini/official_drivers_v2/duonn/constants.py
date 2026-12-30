"""Constantes do Official Driver Plugin da Duonn (Blueprint v2)."""

from typing import Final

from official_driver_framework.constants import DEFAULT_TIMEOUT_SECONDS, FRAMEWORK_VERSION

MANUFACTURER: Final[str] = "Duonn"
PLUGIN_ID: Final[str] = "duonn.atrium_axios"
PLUGIN_NAME: Final[str] = "Duonn Official Driver Plugin"
PLUGIN_VERSION: Final[str] = "1.0.0"

DEFAULT_PORT: Final[int | None] = 8088
DEFAULT_TIMEOUT: Final[float] = DEFAULT_TIMEOUT_SECONDS
DEFAULT_PROTOCOL: Final[str] = "TCP"
SUPPORTED_PROTOCOLS: Final[tuple[str, ...]] = ("TCP",)
SUPPORTED_FAMILIES: Final[tuple[str, ...]] = (
    "Atrium Series",
    "Axios Series",
)
SUPPORTED_MODELS: Final[tuple[str, ...]] = (
    "Atrium 12",
    "Atrium 20",
    "Atrium 20S",
    "Atrium 32",
    "Axios 12",
    "Axios 16",
    "Axios 24",
    "Axios 32",
)
FRAMEWORK_CONTRACT_VERSION: Final[int] = 2
DUONN_FRAMEWORK_VERSION: Final[str] = FRAMEWORK_VERSION
