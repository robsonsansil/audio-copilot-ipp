"""
Metadados canônicos do Official Driver Framework.

Este módulo define o modelo base utilizado por todos os Official Driver
Plugins compatíveis com o Blueprint v2.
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


@dataclass(frozen=True, slots=True)
class OfficialDriverMetadata:
    """
    Metadados canônicos de um Official Driver Plugin.

    Esta classe representa as informações estáticas de identificação de um
    plugin oficial. Todos os fabricantes devem herdar desta classe.
    """

    plugin_id: str
    plugin_name: str
    manufacturer: str

    version: str = DEFAULT_PLUGIN_VERSION

    framework_version: str = FRAMEWORK_VERSION
    contract_version: int = FRAMEWORK_CONTRACT_VERSION

    supported_families: tuple[str, ...] = ()
    supported_models: tuple[str, ...] = ()
    supported_protocols: tuple[str, ...] = DEFAULT_SUPPORTED_PROTOCOLS

    default_port: int | None = DEFAULT_PORT
    default_timeout: float = DEFAULT_TIMEOUT_SECONDS
    default_protocol: str = DEFAULT_PROTOCOL

    # ------------------------------------------------------------------
    # Aliases legados
    # ------------------------------------------------------------------

    def manufacturer_name(self) -> str:
        """Alias legado para manufacturer."""
        return self.manufacturer

    def name(self) -> str:
        """Alias legado para plugin_name."""
        return self.plugin_name

    def version_str(self) -> str:
        """Alias legado para version."""
        return self.version

    @property
    def plugin_version(self) -> str:
        """
        Alias legado para version.

        Mantido para compatibilidade com os testes antigos.
        """
        return self.version

    def families(self) -> tuple[str, ...]:
        """Alias legado para supported_families."""
        return self.supported_families

    def models(self) -> tuple[str, ...]:
        """Alias legado para supported_models."""
        return self.supported_models

    def supports_family(self, family: str) -> bool:
        """
        Indica se o plugin suporta uma família.
        """
        return family in self.supported_families

    def supports_model(self, model: str) -> bool:
        """
        Indica se o plugin suporta um modelo.
        """
        return model in self.supported_models

    # ------------------------------------------------------------------
    # Propriedades auxiliares
    # ------------------------------------------------------------------

    @property
    def identifier(self) -> str:
        """Identificador único do plugin."""
        return self.plugin_id

    @property
    def display_name(self) -> str:
        """Nome amigável do plugin."""
        return self.plugin_name

    # ------------------------------------------------------------------

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer}', "
            f"plugin_name='{self.plugin_name}', "
            f"version='{self.version}')"
        )

