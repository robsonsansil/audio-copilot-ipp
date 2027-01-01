"""
Audio Copilot

Official Driver Plugin
Behringer

Transport session.
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class BehringerSession:
    """
    Representa uma sessão de comunicação entre o Audio Copilot
    e uma console Behringer.
    """

    session_id: str = ""

    connected: bool = False

    authenticated: bool = False

    started_at: datetime | None = None

    last_activity: datetime | None = None

    def connect(self) -> None:
        """
        Inicia a sessão.
        """

        now = datetime.now()

        self.connected = True
        self.started_at = now
        self.last_activity = now

    def disconnect(self) -> None:
        """
        Finaliza a sessão.
        """

        self.connected = False
        self.authenticated = False

    def authenticate(self) -> None:
        """
        Marca a sessão como autenticada.
        """

        if self.connected:
            self.authenticated = True
            self.touch()

    def logout(self) -> None:
        """
        Remove a autenticação da sessão.
        """

        self.authenticated = False

    def touch(self) -> None:
        """
        Atualiza o horário da última atividade.
        """

        self.last_activity = datetime.now()

    @property
    def active(self) -> bool:
        """
        Indica se a sessão está ativa.
        """

        return self.connected
