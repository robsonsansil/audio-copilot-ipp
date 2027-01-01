"""
Audio Copilot

Official Driver Plugin
Midas

Reconnect monitor.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class MidasReconnectMonitor:
    """
    Responsável pelo monitoramento das tentativas de
    reconexão com consoles Midas.

    Nesta implementação inicial o monitor mantém apenas
    informações básicas sobre a quantidade de tentativas de
    reconexão e o estado da última operação. Futuramente
    será integrado ao Console Driver Framework para
    gerenciamento das políticas automáticas de reconexão,
    backoff exponencial, auditoria e estatísticas de
    disponibilidade.
    """

    attempts: int = 0

    max_attempts: int = 5

    connected: bool = False

    last_success: bool = False

    def register_attempt(self) -> None:
        """
        Registra uma nova tentativa de reconexão.
        """

        self.attempts += 1

    def register_success(self) -> None:
        """
        Registra uma reconexão bem-sucedida.
        """

        self.connected = True
        self.last_success = True
        self.attempts = 0

    def register_failure(self) -> None:
        """
        Registra uma tentativa de reconexão sem sucesso.
        """

        self.connected = False
        self.last_success = False

    def can_retry(self) -> bool:
        """
        Indica se uma nova tentativa de reconexão pode ser
        realizada.
        """

        return self.attempts < self.max_attempts

    def reset(self) -> None:
        """
        Reinicia o monitor de reconexão.
        """

        self.attempts = 0
        self.connected = False
        self.last_success = False

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"attempts={self.attempts}, "
            f"max_attempts={self.max_attempts}, "
            f"connected={self.connected})"
        )
