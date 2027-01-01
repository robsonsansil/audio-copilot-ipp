"""
Audio Copilot

Official Driver Plugin
Midas

Heartbeat timeout event.
"""

from dataclasses import dataclass, field
from datetime import UTC, datetime


@dataclass(slots=True)
class MidasHeartbeatTimeoutEvent:
    """
    Representa um evento emitido quando ocorre timeout no
    mecanismo de heartbeat de uma console Midas.

    Nesta implementação inicial o evento contém apenas as
    informações básicas relacionadas ao timeout.
    Futuramente será integrado ao Console Driver Framework
    para monitoramento contínuo da conexão, detecção de
    falhas, auditoria e acionamento automático das políticas
    de reconexão.
    """

    endpoint: str

    timeout: float

    consecutive_failures: int = 1

    timestamp: datetime = field(
        default_factory=lambda: datetime.now(UTC),
    )

    def has_failures(self) -> bool:
        """
        Indica se existem falhas consecutivas registradas.
        """

        return self.consecutive_failures > 0

    def should_reconnect(self) -> bool:
        """
        Indica que o timeout deve iniciar uma tentativa de
        reconexão.
        """

        return self.has_failures()

    def timeout_seconds(self) -> float:
        """
        Retorna o tempo de timeout em segundos.
        """

        return self.timeout

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"endpoint='{self.endpoint}', "
            f"timeout={self.timeout}, "
            f"failures={self.consecutive_failures})"
        )
