"""
Audio Copilot

Official Driver Plugin
Midas

Plugin validator.
"""

from dataclasses import dataclass

from src.official_drivers.midas.plugin import (
    MidasPlugin,
)


@dataclass(slots=True)
class MidasPluginValidator:
    """
    Responsável por validar um Plugin Oficial Midas.

    Nesta implementação inicial são realizadas apenas
    validações básicas da estrutura do plugin. Futuramente
    serão adicionadas verificações de compatibilidade,
    assinatura digital, dependências e versão da API.
    """

    minimum_api_version: str = "1.0"

    def validate(
        self,
        plugin: MidasPlugin,
    ) -> bool:
        """
        Executa todas as validações do plugin.
        """

        return (
            self.validate_metadata(plugin)
            and self.validate_api(plugin)
            and self.validate_enabled(plugin)
        )

    def validate_metadata(
        self,
        plugin: MidasPlugin,
    ) -> bool:
        """
        Verifica se os metadados obrigatórios estão
        preenchidos.
        """

        metadata = plugin.metadata

        return all(
            (
                metadata.name,
                metadata.manufacturer,
                metadata.version,
                metadata.api_version,
            )
        )

    def validate_api(
        self,
        plugin: MidasPlugin,
    ) -> bool:
        """
        Verifica se a versão da API é compatível.
        """

        return (
            plugin.metadata.api_version
            >= self.minimum_api_version
        )

    def validate_enabled(
        self,
        plugin: MidasPlugin,
    ) -> bool:
        """
        Verifica se o plugin está habilitado.
        """

        return plugin.metadata.is_enabled()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"minimum_api_version="
            f"'{self.minimum_api_version}')"
        )