"""
Audio Copilot

Official Driver Plugin
Behringer

Reconnect policy.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class BehringerReconnectPolicy:
    """
    Política de reconexão utilizada pelo Driver Oficial
    Behringer.

    Nesta implementação inicial é utilizado um backoff fixo,
    que poderá evoluir futuramente para estratégias
    exponenciais.
    """

    enabled: bool = True

    max_attempts: int = 5

    retry_interval: float = 5.0

    current_attempt: int = 0

    def can_retry(self) -> bool:
        """
        Indica se uma nova tentativa de reconexão é permitida.
        """

        return (
            self.enabled
            and self.current_attempt < self.max_attempts
        )

    def next_attempt(self) -> bool:
        """
        Registra uma nova tentativa de reconexão.

        Returns
        -------
        bool
            True quando a tentativa foi registrada.
            False quando o limite já foi atingido.
        """

        if not self.can_retry():
            return False

        self.current_attempt += 1
        return True

    def reset(self) -> None:
        """
        Reinicia o contador de tentativas.
        """

        self.current_attempt = 0

    @property
    def remaining_attempts(self) -> int:
        """
        Quantidade de tentativas restantes.
        """

        remaining = self.max_attempts - self.current_attempt
        return max(0, remaining)
