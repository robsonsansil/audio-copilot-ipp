"""
Audio Copilot

Official Driver Plugin
Midas

Plugin loader.
"""

from dataclasses import dataclass

from src.official_drivers.midas.plugin import (
    MidasPlugin,
)


@dataclass(slots=True)
class MidasPluginLoader:
    """
    Responsável pelo carregamento do Plugin Oficial Midas.

    Nesta implementação inicial o carregador apenas instancia
    e controla o ciclo de vida básico do plugin. Futuramente
    será integrado ao Console Driver Framework para descoberta
    automática, validação e carregamento dinâmico.
    """

    def load(self) -> MidasPlugin:
        """
        Cria e carrega uma nova instância do plugin.
        """

        plugin = MidasPlugin()
        plugin.load()

        return plugin

    def unload(
        self,
        plugin: MidasPlugin,
    ) -> None:
        """
        Descarrega um plugin.
        """

        plugin.unload()

    def reload(
        self,
        plugin: MidasPlugin,
    ) -> MidasPlugin:
        """
        Recarrega um plugin.
        """

        plugin.unload()

        new_plugin = MidasPlugin()
        new_plugin.load()

        return new_plugin

    def is_loaded(
        self,
        plugin: MidasPlugin,
    ) -> bool:
        """
        Indica se o plugin encontra-se carregado.
        """

        return plugin.is_loaded

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}()"
        )