"""
Audio Copilot

Official Driver Plugin
Behringer

Connection information model.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class ConnectionInfo:
    """
    Representa as informações de uma conexão com uma console
    Behringer.

    Esta classe reúne os principais dados utilizados pelo
    Driver Oficial para estabelecer, monitorar e identificar
    uma conexão ativa com a console.
    """

    host: str = ""

    port: int = 10023

    protocol: str = "TCP"

    connected: bool = False

    authenticated: bool = False

    secure: bool = False

    session_id: str = ""

    timeout: float = 5.0

    keep_alive: bool = True

    def endpoint(self) -> str:
        """
        Retorna o endpoint da conexão.
        """

        return f"{self.host}:{self.port}"

    def is_connected(self) -> bool:
        """
        Indica se a conexão está estabelecida.
        """

        return self.connected

    def is_authenticated(self) -> bool:
        """
        Indica se a conexão está autenticada.
        """

        return self.authenticated

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"endpoint='{self.endpoint()}', "
            f"protocol='{self.protocol}', "
            f"connected={self.connected})"
        )
