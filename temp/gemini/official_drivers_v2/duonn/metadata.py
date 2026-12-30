"""Metadados canônicos do Official Driver Plugin da Duonn."""

from dataclasses import dataclass

from official_driver_framework.metadata import OfficialDriverMetadata

from .constants import (
    DEFAULT_PORT,
    DEFAULT_PROTOCOL,
    DEFAULT_TIMEOUT,
    DUONN_FRAMEWORK_VERSION,
    FRAMEWORK_CONTRACT_VERSION,
    MANUFACTURER,
    PLUGIN_ID,
    PLUGIN_NAME,
    PLUGIN_VERSION,
    SUPPORTED_FAMILIES,
    SUPPORTED_MODELS,
    SUPPORTED_PROTOCOLS,
)


@dataclass(frozen=True)
class DuonnMetadata(OfficialDriverMetadata):
    """Metadados da Duonn alinhados ao Blueprint v2."""

    plugin_id: str = PLUGIN_ID
    plugin_name: str = PLUGIN_NAME
    manufacturer: str = MANUFACTURER
    version: str = PLUGIN_VERSION
    framework_version: str = DUONN_FRAMEWORK_VERSION
    contract_version: int = FRAMEWORK_CONTRACT_VERSION
    supported_families: tuple[str, ...] = SUPPORTED_FAMILIES
    supported_models: tuple[str, ...] = SUPPORTED_MODELS
    supported_protocols: tuple[str, ...] = SUPPORTED_PROTOCOLS
    default_port: int | None = DEFAULT_PORT
    default_timeout: float = DEFAULT_TIMEOUT
    default_protocol: str = DEFAULT_PROTOCOL

    def manufacturer_name(self) -> str:
        return self.manufacturer

    def families(self) -> tuple[str, ...]:
        return self.supported_families

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer}', "
            f"plugin_name='{self.plugin_name}', "
            f"plugin_version='{self.version}')"
        )


DUONN_METADATA = DuonnMetadata()
