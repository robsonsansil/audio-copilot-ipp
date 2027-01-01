"""
Audio Copilot

Official Driver Plugin
Midas

Reconnect policy.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class MidasReconnectPolicy:
    """
    Define a política de reconexão utilizada pelo Driver
    Oficial Midas.

    Nesta implementação inicial a política mantém apenas os
    parâmetros básicos de reconexão. Futuramente será
    integrada ao Console Driver Framework para implementar
    estratégias como backoff exponencial, limite de tentativas
    e reconexão automática inteligente.
    """

    enabled: bool = True

    max_attempts: int = 5

    retry_interval: float = 5.0

    attempts: int = 0

    def reset(self) -> None:
        """
        Reinicia o contador de tentativas.
        """

        self.attempts = 0

    def register_attempt(self) -> None:
        """
        Registra uma nova tentativa de reconexão.
        """

        self.attempts += 1

    def can_retry(self) -> bool:
        """
        Indica se uma nova tentativa pode ser realizada.
        """

        return (
            self.enabled
            and self.attempts < self.max_attempts
        )

    def has_exceeded_attempts(self) -> bool:
        """
        Indica se o limite de tentativas foi atingido.
        """

        return self.attempts >= self.max_attempts

    def is_enabled(self) -> bool:
        """
        Indica se a política de reconexão está habilitada.
        """

        return self.enabled

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"enabled={self.enabled}, "
            f"attempts={self.attempts}, "
            f"max_attempts={self.max_attempts})"
        )
