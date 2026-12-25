"""
Audio Copilot

Official Driver Plugin
Midas

Plugin metadata.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class MidasPluginMetadata:
    """
    Metadados do Plugin Oficial Midas.

    Esta classe descreve as principais informações do plugin,
    permitindo sua identificação pelo Console Driver
    Framework.
    """

    name: str = "Midas Official Driver"

    manufacturer: str = "Midas"

    version: str = "1.0.0"

    api_version: str = "1.0"

    author: str = "Audio Copilot"

    license: str = "MIT"

    description: str = (
        "Official Driver Plugin for Midas digital consoles."
    )

    website: str = "https://www.midasconsoles.com"

    enabled: bool = True

    supports_hot_reload: bool = True

    def is_enabled(self) -> bool:
        """
        Indica se o plugin está habilitado.
        """

        return self.enabled

    def identifier(self) -> str:
        """
        Retorna um identificador único do plugin.
        """

        return (
            f"{self.manufacturer}:"
            f"{self.name}:"
            f"{self.version}"
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"name='{self.name}', "
            f"version='{self.version}', "
            f"enabled={self.enabled})"
        )