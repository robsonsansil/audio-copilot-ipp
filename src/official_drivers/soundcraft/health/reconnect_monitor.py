"""
Audio Copilot

Official Driver Plugin
Soundcraft

Reconnect Monitor.
"""


class ReconnectMonitor:
    """
    Responsável por monitorar as tentativas de
    reconexão com uma console Soundcraft.

    Nesta primeira implementação apenas os
    contadores são mantidos em memória.
    """

    def __init__(self) -> None:
        self._attempts = 0
        self._successful = 0
        self._failed = 0

    @property
    def attempts(self) -> int:
        """
        Retorna a quantidade de tentativas de
        reconexão realizadas.
        """
        return self._attempts

    @property
    def successful(self) -> int:
        """
        Retorna a quantidade de reconexões
        bem-sucedidas.
        """
        return self._successful

    @property
    def failed(self) -> int:
        """
        Retorna a quantidade de reconexões
        malsucedidas.
        """
        return self._failed

    @property
    def success_rate(self) -> float:
        """
        Retorna a taxa de sucesso das tentativas
        de reconexão.
        """
        if self._attempts == 0:
            return 0.0

        return (self._successful / self._attempts) * 100.0

    def register_success(self) -> None:
        """
        Registra uma reconexão bem-sucedida.
        """
        self._attempts += 1
        self._successful += 1

    def register_failure(self) -> None:
        """
        Registra uma tentativa de reconexão
        malsucedida.
        """
        self._attempts += 1
        self._failed += 1

    def reset(self) -> None:
        """
        Reinicia completamente o monitor.
        """
        self._attempts = 0
        self._successful = 0
        self._failed = 0

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"attempts={self.attempts}, "
            f"successful={self.successful}, "
            f"failed={self.failed}, "
            f"success_rate={self.success_rate:.2f}%)"
        )
