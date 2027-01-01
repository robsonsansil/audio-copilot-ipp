"""
Audio Copilot

Official Driver Plugin
Midas

Reconnect event.
"""

from dataclasses import dataclass, field
from datetime import UTC, datetime


@dataclass(slots=True)
class MidasReconnectEvent:
    """
    Representa um evento emitido durante uma tentativa de
    reconexão com uma console Midas.

    Nesta implementação inicial o evento contém apenas as
    informações básicas da tentativa de reconexão.
    Futuramente será integrado ao Console Driver Framework
    para monitoramento da conectividade, auditoria,
    estatísticas e gerenciamento automático das políticas
    de reconexão.
    """

    endpoint: str

    attempt: int

    max_attempts: int

    success: bool = False

    timestamp: datetime = field(
        default_factory=lambda: datetime.now(UTC),
    )

    def has_succeeded(self) -> bool:
        """
        Indica se a tentativa foi bem-sucedida.
        """

        return self.success

    def has_failed(self) -> bool:
        """
        Indica se a tentativa falhou.
        """

        return not self.success

    def is_last_attempt(self) -> bool:
        """
        Indica se esta é a última tentativa prevista pela
        política de reconexão.
        """

        return self.attempt >= self.max_attempts

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"endpoint='{self.endpoint}', "
            f"attempt={self.attempt}, "
            f"success={self.success})"
        )
