"""
Audio Copilot

Official Driver Plugin
Midas

Plugin registry.
"""

from src.official_drivers.midas.plugin import (
    MidasPlugin,
)


class MidasPluginRegistry:
    """
    Registro de plugins oficiais da Midas.
    """

    def __init__(self) -> None:
        self._plugins: dict[str, MidasPlugin] = {}

    @property
    def plugins(self) -> dict[str, MidasPlugin]:
        """
        Retorna os plugins registrados.
        """
        return self._plugins

    @property
    def count(self) -> int:
        """
        Quantidade de plugins registrados.
        """
        return len(self._plugins)

    def register(
        self,
        plugin: MidasPlugin,
    ) -> None:
        """
        Registra um plugin.
        """
        self._plugins[plugin.name] = plugin

    def unregister(
        self,
        name: str,
    ) -> None:
        """
        Remove um plugin do registro.
        """
        self._plugins.pop(name, None)

    def get(
        self,
        name: str,
    ) -> MidasPlugin | None:
        """
        Obtém um plugin pelo nome.
        """
        return self._plugins.get(name)

    def contains(
        self,
        name: str,
    ) -> bool:
        """
        Verifica se um plugin está registrado.
        """
        return name in self._plugins

    def clear(self) -> None:
        """
        Remove todos os plugins registrados.
        """
        self._plugins.clear()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"count={self.count})"
        )
