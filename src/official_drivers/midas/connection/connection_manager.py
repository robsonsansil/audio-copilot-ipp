"""
Audio Copilot

Official Driver Plugin
Midas

Connection manager.
"""

from dataclasses import dataclass

from src.official_drivers.midas.models.connection_info import (
    ConnectionInfo,
)


@dataclass(slots=True)
class MidasConnectionManager:
    """
    Responsável pelo gerenciamento da conexão com consoles
    Midas.

    Nesta implementação inicial o gerenciador controla apenas
    o estado lógico da conexão. Futuramente será integrado ao
    transporte TCP/UDP e ao Console Driver Framework para
    gerenciamento completo da comunicação.
    """

    connection: ConnectionInfo

    def connect(self) -> None:
        """
        Estabelece a conexão com a console.
        """

        self.connection.connected = True

    def disconnect(self) -> None:
        """
        Encerra a conexão com a console.
        """

        self.connection.connected = False
        self.connection.authenticated = False

    def authenticate(self) -> None:
        """
        Autentica a conexão.

        A autenticação somente ocorre quando existe uma
        conexão ativa.
        """

        if self.connection.connected:
            self.connection.authenticated = True

    def unauthenticate(self) -> None:
        """
        Remove a autenticação da conexão.
        """

        self.connection.authenticated = False

    @property
    def is_connected(self) -> bool:
        """
        Indica se existe uma conexão ativa.
        """

        return self.connection.connected

    @property
    def is_authenticated(self) -> bool:
        """
        Indica se a conexão está autenticada.
        """

        return self.connection.authenticated

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"endpoint='{self.connection.endpoint()}', "
            f"connected={self.connection.connected}, "
            f"authenticated="
            f"{self.connection.authenticated})"
        )
