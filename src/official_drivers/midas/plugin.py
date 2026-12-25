"""
Audio Copilot

Official Driver Plugin
Midas

Plugin.
"""

from dataclasses import dataclass, field

from src.official_drivers.midas.metadata import (
    MidasPluginMetadata,
)


@dataclass(slots=True)
class MidasPlugin:
    """
    Plugin Oficial da Midas.

    Esta classe representa o ponto de entrada do Driver
    Oficial Midas e fornece informações básicas utilizadas
    pelo Console Driver Framework para gerenciamento do
    ciclo de vida do plugin.
    """

    metadata: MidasPluginMetadata = field(
        default_factory=MidasPluginMetadata,
    )

    loaded: bool = False

    started: bool = False

    def load(self) -> None:
        """
        Carrega o plugin.
        """

        self.loaded = True

    def unload(self) -> None:
        """
        Descarrega o plugin.
        """

        self.started = False
        self.loaded = False

    def start(self) -> None:
        """
        Inicia o plugin.
        """

        if self.loaded:
            self.started = True

    def stop(self) -> None:
        """
        Interrompe o plugin.
        """

        self.started = False

    @property
    def is_loaded(self) -> bool:
        """
        Indica se o plugin está carregado.
        """

        return self.loaded

    @property
    def is_started(self) -> bool:
        """
        Indica se o plugin está em execução.
        """

        return self.started

    @property
    def name(self) -> str:
        """
        Retorna o nome do plugin.
        """

        return self.metadata.name

    @property
    def version(self) -> str:
        """
        Retorna a versão do plugin.
        """

        return self.metadata.version

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"name='{self.name}', "
            f"version='{self.version}', "
            f"loaded={self.loaded}, "
            f"started={self.started})"
        )