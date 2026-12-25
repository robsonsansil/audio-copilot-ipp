"""
Audio Copilot

Official Driver Plugin
Midas

Plugin registry.
"""

from dataclasses import dataclass, field

from src.official_drivers.midas.plugin import (
    MidasPlugin,
)


@dataclass(slots=True)
class MidasPluginRegistry:
    """
    Registro de plugins oficiais da Midas.

    Nesta implementação inicial o registro mantém apenas os
    plugins carregados em memória. Futuramente será integrado
    ao Console Driver Framework para descoberta e
    gerenciamento automático de plugins.
    """

    plugins: dict[str, MidasPlugin] = field(
        default_factory=dict,
    )

    def register(
        self,
        plugin: MidasPlugin,
    ) -> None:
        """
        Registra um plugin.
        """

        self.plugins[plugin.name] = plugin

    def unregister(
        self,
        name: str,
    ) -> None:
        """
        Remove um plugin do registro.
        """

        self.plugins.pop(name, None)

    def get(
        self,
        name: str,
    ) -> MidasPlugin | None:
        """
        Retorna um plugin pelo nome.
        """

        return self.plugins.get(name)

    def contains(
        self,
        name: str,
    ) -> bool:
        """
        Verifica se um plugin está registrado.
        """

        return name in self.plugins

    def clear(self) -> None:
        """
        Remove todos os plugins registrados.
        """

        self.plugins.clear()

    @property
    def count(self) -> int:
        """
        Retorna a quantidade de plugins registrados.
        """

        return len(self.plugins)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"count={self.count})"
        )