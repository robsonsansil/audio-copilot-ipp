"""Metadados canônicos do Official Driver Plugin da DiGiCo."""

from dataclasses import dataclass

from official_driver_framework.metadata import OfficialDriverMetadata

from .constants import (
    DEFAULT_PORT, DEFAULT_PROTOCOL, DEFAULT_TIMEOUT, DIGICO_FRAMEWORK_VERSION,
    FRAMEWORK_CONTRACT_VERSION, MANUFACTURER, PLUGIN_ID, PLUGIN_NAME,
    PLUGIN_VERSION, SUPPORTED_FAMILIES, SUPPORTED_MODELS, SUPPORTED_PROTOCOLS,
)


@dataclass(frozen=True)
class DiGiCoMetadata(OfficialDriverMetadata):
    plugin_id: str = PLUGIN_ID
    plugin_name: str = PLUGIN_NAME
    manufacturer: str = MANUFACTURER
    version: str = PLUGIN_VERSION
    framework_version: str = DIGICO_FRAMEWORK_VERSION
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


DIGICO_METADATA = DiGiCoMetadata()
