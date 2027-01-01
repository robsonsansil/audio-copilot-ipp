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
    """

    minimum_api_version: str = "1.0.0"

    def validate(self, plugin: MidasPlugin) -> bool:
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
        Valida os metadados obrigatórios.
        """

        metadata = plugin.metadata

        return all(
            (
                bool(metadata.plugin_id),
                bool(metadata.plugin_name),
                bool(metadata.manufacturer),
                bool(metadata.version),
                bool(metadata.framework_version),
                bool(metadata.author),
                bool(metadata.license),
            )
        )

    def validate_api(
        self,
        plugin: MidasPlugin,
    ) -> bool:
        """
        Valida a versão mínima do framework.
        """

        return (
            plugin.metadata.framework_version
            >= self.minimum_api_version
        )

    def validate_enabled(
        self,
        plugin: MidasPlugin,
    ) -> bool:
        """
        Verifica se o plugin está habilitado.
        """

        return plugin.metadata.enabled

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"minimum_api_version="
            f"'{self.minimum_api_version}')"
        )
