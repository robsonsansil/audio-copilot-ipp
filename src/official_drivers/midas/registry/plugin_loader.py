"""
Audio Copilot

Official Driver Plugin
Midas

Plugin loader.
"""

from src.official_drivers.midas.plugin import (
    MidasPlugin,
)


class MidasPluginLoader:
    """
    Responsável pelo carregamento do Plugin Oficial Midas.
    """

    def load(self) -> MidasPlugin:
        """
        Cria uma nova instância do plugin, realiza seu
        carregamento e a retorna.
        """

        plugin = MidasPlugin()
        plugin.load()

        return plugin

    def unload(
        self,
        plugin: MidasPlugin,
    ) -> None:
        """
        Descarrega uma instância do plugin.
        """

        plugin.unload()

    def reload(
        self,
        plugin: MidasPlugin,
    ) -> MidasPlugin:
        """
        Descarrega a instância atual e cria uma nova
        instância carregada.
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
        Retorna True quando o plugin estiver carregado.
        """

        return plugin.is_loaded

    def __repr__(self) -> str:
        """
        Representação textual do loader.
        """

        return f"{self.__class__.__name__}()"
