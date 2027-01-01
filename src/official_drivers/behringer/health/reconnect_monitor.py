"""
Audio Copilot

Official Driver Plugin
Behringer

Reconnect monitor.
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class BehringerReconnectMonitor:
    """
    Responsável por monitorar o processo de reconexão com uma
    console Behringer.

    Nesta implementação inicial o monitor mantém apenas as
    estatísticas de tentativas e o estado atual da
    reconexão.
    """

    reconnecting: bool = False

    attempts: int = 0

    successful_reconnects: int = 0

    failed_reconnects: int = 0

    last_attempt: datetime | None = None

    last_success: datetime | None = None

    def start(self) -> None:
        """
        Inicia uma tentativa de reconexão.
        """

        self.reconnecting = True
        self.attempts += 1
        self.last_attempt = datetime.now()

    def success(self) -> None:
        """
        Registra uma reconexão bem-sucedida.
        """

        self.reconnecting = False
        self.successful_reconnects += 1
        self.last_success = datetime.now()

    def failure(self) -> None:
        """
        Registra uma tentativa de reconexão sem sucesso.
        """

        self.reconnecting = False
        self.failed_reconnects += 1

    def reset(self) -> None:
        """
        Reinicia todas as estatísticas.
        """

        self.reconnecting = False
        self.attempts = 0
        self.successful_reconnects = 0
        self.failed_reconnects = 0
        self.last_attempt = None
        self.last_success = None

    @property
    def success_rate(self) -> float:
        """
        Retorna a taxa de sucesso das reconexões.
        """

        if self.attempts == 0:
            return 0.0

        return (
            self.successful_reconnects
            / self.attempts
        ) * 100.0

    @property
    def failure_rate(self) -> float:
        """
        Retorna a taxa de falha das reconexões.
        """

        if self.attempts == 0:
            return 0.0

        return (
            self.failed_reconnects
            / self.attempts
        ) * 100.0

    @property
    def is_reconnecting(self) -> bool:
        """
        Indica se uma reconexão está em andamento.
        """

        return self.reconnecting

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"attempts={self.attempts}, "
            f"successes={self.successful_reconnects}, "
            f"failures={self.failed_reconnects}, "
            f"reconnecting={self.reconnecting})"
        )
