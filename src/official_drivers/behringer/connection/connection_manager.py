"""
Audio Copilot

Official Driver Plugin
Behringer

Connection manager.
"""

from dataclasses import dataclass

from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


@dataclass(slots=True)
class BehringerConnectionManager:
    """
    Responsável por gerenciar a conexão com uma console
    Behringer.

    Nesta implementação inicial, apenas mantém o estado da
    conexão em memória.
    """

    console: ConsoleInfo | None = None

    connected: bool = False

    def connect(
        self,
        console: ConsoleInfo,
    ) -> bool:
        """
        Estabelece uma conexão com a console.
        """

        self.console = console
        self.connected = True
        return True

    def disconnect(self) -> None:
        """
        Encerra a conexão atual.
        """

        self.console = None
        self.connected = False

    def reconnect(self) -> bool:
        """
        Reconecta utilizando a última console conhecida.
        """

        if self.console is None:
            return False

        self.connected = True
        return True

    def is_connected(self) -> bool:
        """
        Retorna o estado atual da conexão.
        """

        return self.connected
