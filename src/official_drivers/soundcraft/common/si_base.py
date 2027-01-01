"""
Audio Copilot

Official Driver Plugin
Soundcraft

SI Base.
"""

from dataclasses import dataclass

from ..models.console_info import ConsoleInfo


@dataclass(slots=True)
class SIBase:
    """
    Classe base para todas as consoles da família
    Soundcraft Si.

    Nesta primeira implementação a classe apenas
    mantém as informações básicas da console e seu
    estado lógico de conexão.
    """

    console_info: ConsoleInfo

    connected: bool = False

    @property
    def family(self) -> str:
        """
        Retorna a família da console.
        """
        return self.console_info.family

    @property
    def model(self) -> str:
        """
        Retorna o modelo da console.
        """
        return self.console_info.model

    @property
    def manufacturer(self) -> str:
        """
        Retorna o fabricante da console.
        """
        return self.console_info.manufacturer

    def connect(self) -> None:
        """
        Marca a console como conectada.
        """
        self.connected = True

    def disconnect(self) -> None:
        """
        Marca a console como desconectada.
        """
        self.connected = False

    def reset(self) -> None:
        """
        Reinicia completamente o estado da
        console.
        """
        self.connected = False
        self.console_info.reset()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"model='{self.model}', "
            f"connected={self.connected})"
        )
