"""
Audio Copilot

Official Driver Plugin
Midas

Console lost event.
"""

from dataclasses import dataclass, field
from datetime import UTC, datetime


@dataclass(slots=True)
class MidasConsoleLostEvent:
    """
    Representa um evento emitido quando uma console Midas
    deixa de ser encontrada durante o processo de
    monitoramento da rede.

    Nesta implementação inicial o evento contém apenas as
    informações básicas necessárias para identificar a
    console perdida. Futuramente será integrado ao Console
    Driver Framework para propagação de eventos,
    monitoramento contínuo da rede, auditoria e recuperação
    automática de conexões.
    """

    model: str

    ip_address: str

    serial_number: str = ""

    reason: str = ""

    timestamp: datetime = field(
        default_factory=lambda: datetime.now(UTC),
    )

    def endpoint(self) -> str:
        """
        Retorna o endereço utilizado para identificar a
        console.
        """

        return self.ip_address

    def has_serial_number(self) -> bool:
        """
        Indica se a console possui número de série.
        """

        return bool(self.serial_number)

    def has_reason(self) -> bool:
        """
        Indica se foi informado um motivo para a perda da
        console.
        """

        return bool(self.reason)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"model='{self.model}', "
            f"ip='{self.ip_address}', "
            f"reason='{self.reason}')"
        )
