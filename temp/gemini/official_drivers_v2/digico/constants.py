"""Constantes do Official Driver Plugin da DiGiCo (Blueprint v2)."""

from typing import Final

from official_driver_framework.constants import (
    DEFAULT_PROTOCOL as _FRAMEWORK_DEFAULT_PROTOCOL,
    DEFAULT_SUPPORTED_PROTOCOLS,
    DEFAULT_TIMEOUT_SECONDS,
    FRAMEWORK_VERSION,
)

MANUFACTURER: Final[str] = "DiGiCo"
PLUGIN_ID: Final[str] = "digico.quantum_sd_s"
PLUGIN_NAME: Final[str] = "DiGiCo Official Driver Plugin"
PLUGIN_VERSION: Final[str] = "1.0.0"

DEFAULT_PORT: Final[int | None] = None
DEFAULT_TIMEOUT: Final[float] = DEFAULT_TIMEOUT_SECONDS
DEFAULT_PROTOCOL: Final[str] = _FRAMEWORK_DEFAULT_PROTOCOL
SUPPORTED_PROTOCOLS: Final[tuple[str, ...]] = DEFAULT_SUPPORTED_PROTOCOLS
SUPPORTED_FAMILIES: Final[tuple[str, ...]] = ("Quantum Series", "SD Series", "S Series")
SUPPORTED_MODELS: Final[tuple[str, ...]] = ("Quantum 225", "Quantum 338", "SD12", "SD9", "S21", "S31")
FRAMEWORK_CONTRACT_VERSION: Final[int] = 2
DIGICO_FRAMEWORK_VERSION: Final[str] = FRAMEWORK_VERSION
