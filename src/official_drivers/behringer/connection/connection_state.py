"""
Audio Copilot

Official Driver Plugin
Behringer

Connection state.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class BehringerConnectionState:
    """
    Representa o estado atual da conexão com uma console
    Behringer.
    """

    connected: bool = False

    authenticated: bool = False

    reconnecting: bool = False

    last_error: str | None = None

    def connect(self) -> None:
        """
        Marca a conexão como estabelecida.
        """

        self.connected = True
        self.reconnecting = False
        self.last_error = None

    def disconnect(
        self,
        error: str | None = None,
    ) -> None:
        """
        Marca a conexão como encerrada.
        """

        self.connected = False
        self.authenticated = False
        self.reconnecting = False
        self.last_error = error

    def authenticate(self) -> None:
        """
        Marca a conexão como autenticada.
        """

        if self.connected:
            self.authenticated = True

    def start_reconnect(self) -> None:
        """
        Inicia o processo de reconexão.
        """

        self.connected = False
        self.authenticated = False
        self.reconnecting = True

    def finish_reconnect(self) -> None:
        """
        Finaliza o processo de reconexão.
        """

        self.connected = True
        self.reconnecting = False
        self.last_error = None

    def reset(self) -> None:
        """
        Retorna o estado para os valores iniciais.
        """

        self.connected = False
        self.authenticated = False
        self.reconnecting = False
        self.last_error = None
