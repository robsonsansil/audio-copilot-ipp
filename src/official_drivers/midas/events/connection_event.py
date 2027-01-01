"""
Audio Copilot

Official Driver Plugin
Midas

Connection event.
"""

from dataclasses import dataclass
from datetime import datetime, UTC


@dataclass(slots=True)
class MidasConnectionEvent:
    """
    Representa um evento relacionado ao estado da conexão
    com uma console Midas.

    Nesta implementação inicial o evento contém apenas as
    informações básicas necessárias para identificar uma
    mudança de estado da conexão. Futuramente será integrado
    ao Console Driver Framework para propagação de eventos,
    auditoria, monitoramento e notificação dos componentes
    da plataforma.
    """

    event_type: str

    endpoint: str

    connected: bool

    timestamp: datetime = datetime.now(UTC)

    description: str = ""

    def is_connected(self) -> bool:
        """
        Indica se o evento representa uma conexão ativa.
        """

        return self.connected

    def is_disconnected(self) -> bool:
        """
        Indica se o evento representa uma desconexão.
        """

        return not self.connected

    def has_description(self) -> bool:
        """
        Indica se existe uma descrição para o evento.
        """

        return bool(self.description)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"event_type='{self.event_type}', "
            f"endpoint='{self.endpoint}', "
            f"connected={self.connected})"
        )
