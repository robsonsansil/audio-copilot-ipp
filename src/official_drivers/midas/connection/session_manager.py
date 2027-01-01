"""
Audio Copilot

Official Driver Plugin
Midas

Session manager.
"""

from dataclasses import dataclass

from src.official_drivers.midas.models.connection_info import (
    ConnectionInfo,
)


@dataclass(slots=True)
class MidasSessionManager:
    """
    Responsável pelo gerenciamento da sessão de comunicação
    com uma console Midas.

    Nesta implementação inicial o gerenciador controla apenas
    o ciclo de vida lógico da sessão. Futuramente será
    integrado ao Console Driver Framework para gerenciamento
    de sessões autenticadas e renovação automática.
    """

    connection: ConnectionInfo

    def open_session(
        self,
        session_id: str,
    ) -> None:
        """
        Abre uma nova sessão.
        """

        self.connection.session_id = session_id
        self.connection.authenticated = True

    def close_session(self) -> None:
        """
        Encerra a sessão ativa.
        """

        self.connection.session_id = ""
        self.connection.authenticated = False

    def reset_session(self) -> None:
        """
        Reinicia a sessão.
        """

        self.close_session()

    @property
    def has_session(self) -> bool:
        """
        Indica se existe uma sessão ativa.
        """

        return bool(self.connection.session_id)

    @property
    def session_id(self) -> str:
        """
        Retorna o identificador da sessão.
        """

        return self.connection.session_id

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"session_id='{self.connection.session_id}', "
            f"authenticated="
            f"{self.connection.authenticated})"
        )
