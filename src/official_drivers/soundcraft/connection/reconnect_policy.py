"""
Audio Copilot

Official Driver Plugin
Soundcraft

Reconnect Policy.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class ReconnectPolicy:
    """
    Define a política de reconexão utilizada pelo
    Connection Manager.

    Nesta primeira implementação apenas os parâmetros
    são armazenados. Nenhuma tentativa automática de
    reconexão é realizada.
    """

    enabled: bool = True

    max_attempts: int = 5

    retry_interval: float = 5.0

    exponential_backoff: bool = True

    backoff_factor: float = 2.0

    _attempts: int = 0

    @property
    def attempts(self) -> int:
        """
        Retorna a quantidade de tentativas realizadas.
        """
        return self._attempts

    @property
    def can_retry(self) -> bool:
        """
        Indica se uma nova tentativa pode ser realizada.
        """
        return (
            self.enabled
            and self._attempts < self.max_attempts
        )

    def register_attempt(self) -> None:
        """
        Registra uma nova tentativa de reconexão.
        """
        if self.can_retry:
            self._attempts += 1

    def reset(self) -> None:
        """
        Reinicia o contador de tentativas.
        """
        self._attempts = 0

    def current_interval(self) -> float:
        """
        Retorna o intervalo de espera antes da próxima
        tentativa de reconexão.
        """
        if (
            not self.exponential_backoff
            or self._attempts == 0
        ):
            return self.retry_interval

        return (
            self.retry_interval
            * (self.backoff_factor ** (self._attempts - 1))
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"enabled={self.enabled}, "
            f"attempts={self.attempts}, "
            f"max_attempts={self.max_attempts})"
        )
