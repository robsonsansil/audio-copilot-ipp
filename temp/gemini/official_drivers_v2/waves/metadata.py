"""Metadados canônicos do Official Driver Plugin da Waves."""

from dataclasses import dataclass

from official_driver_framework.metadata import OfficialDriverMetadata

from .constants import (
    FRAMEWORK_CONTRACT_VERSION,
    WAVES_FRAMEWORK_VERSION,
    MANUFACTURER,
    PLUGIN_ID,
    PLUGIN_NAME,
    PLUGIN_VERSION,
    SUPPORTED_FAMILIES,
    SUPPORTED_MODELS,
    SUPPORTED_PROTOCOLS,
)


@dataclass(frozen=True)
class WavesMetadata(OfficialDriverMetadata):
    plugin_id: str = PLUGIN_ID
    plugin_name: str = PLUGIN_NAME
    manufacturer: str = MANUFACTURER
    version: str = PLUGIN_VERSION
    framework_version: str = WAVES_FRAMEWORK_VERSION
    contract_version: int = FRAMEWORK_CONTRACT_VERSION
    supported_families: tuple[str, ...] = SUPPORTED_FAMILIES
    supported_models: tuple[str, ...] = SUPPORTED_MODELS
    supported_protocols: tuple[str, ...] = SUPPORTED_PROTOCOLS

    def manufacturer_name(self) -> str:
        return self.manufacturer

    def families(self) -> tuple[str, ...]:
        return self.supported_families


WAVES_METADATA = WavesMetadata()
