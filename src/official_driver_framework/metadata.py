"""
Metadados canônicos do Official Driver Framework.

Este módulo define o modelo base utilizado por todos os
Official Driver Plugins compatíveis com o Official Driver
Framework.
"""

from __future__ import annotations

from dataclasses import dataclass

from .constants import (
    DEFAULT_PLUGIN_VERSION,
    DEFAULT_PORT,
    DEFAULT_PROTOCOL,
    DEFAULT_SUPPORTED_PROTOCOLS,
    DEFAULT_TIMEOUT_SECONDS,
    FRAMEWORK_CONTRACT_VERSION,
    FRAMEWORK_VERSION,
)


@dataclass(
    frozen=True,
    slots=True,
)
class OfficialDriverMetadata:
    """
    Metadados canônicos de um Official Driver Plugin.

    Esta classe representa as informações estáticas de
    identificação de um Official Driver Plugin.

    Todos os fabricantes devem utilizar esta classe como
    modelo para seus metadados.
    """

    plugin_id: str
    plugin_name: str
    manufacturer: str

    version: str = DEFAULT_PLUGIN_VERSION

    framework_version: str = FRAMEWORK_VERSION
    contract_version: int = FRAMEWORK_CONTRACT_VERSION

    description: str = ""
    website: str = ""
    author: str = "Audio Copilot"
    license: str = "MIT"

    supported_families: tuple[str, ...] = ()
    supported_models: tuple[str, ...] = ()
    supported_protocols: tuple[str, ...] = (
        DEFAULT_SUPPORTED_PROTOCOLS
    )

    official: bool = True
    enabled: bool = True

    default_port: int | None = DEFAULT_PORT
    default_timeout: float = DEFAULT_TIMEOUT_SECONDS
    default_protocol: str = DEFAULT_PROTOCOL

    @property
    def identifier(self) -> str:
        """
        Identificador único do plugin.
        """
        return self.plugin_id

    @property
    def display_name(self) -> str:
        """
        Nome amigável do plugin.
        """
        return self.plugin_name

    @property
    def plugin_version(self) -> str:
        """
        Alias para version.
        """
        return self.version

    def manufacturer_name(self) -> str:
        """
        Alias para manufacturer.
        """
        return self.manufacturer

    def name(self) -> str:
        """
        Alias para plugin_name.
        """
        return self.plugin_name

    def version_str(self) -> str:
        """
        Alias para version.
        """
        return self.version

    def families(self) -> tuple[str, ...]:
        """
        Alias para supported_families.
        """
        return self.supported_families

    def models(self) -> tuple[str, ...]:
        """
        Alias para supported_models.
        """
        return self.supported_models

    def supports_family(
        self,
        family: str,
    ) -> bool:
        """
        Indica se o plugin suporta uma família.
        """
        return family in self.supported_families

    def supports_model(
        self,
        model: str,
    ) -> bool:
        """
        Indica se o plugin suporta um modelo.
        """
        return model in self.supported_models

    def __repr__(self) -> str:
        """
        Retorna uma representação textual dos
        principais metadados do plugin.
        """
        return (
            f"{self.__class__.__name__}("
            f"plugin_id='{self.plugin_id}', "
            f"manufacturer='{self.manufacturer}', "
            f"plugin_name='{self.plugin_name}', "
            f"version='{self.version}')"
        )

