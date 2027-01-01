"""
Audio Copilot

Official Driver Plugin
Midas

Console found event.
"""

from dataclasses import dataclass, field
from datetime import UTC, datetime


@dataclass(slots=True)
class MidasConsoleFoundEvent:
    """
    Representa um evento emitido quando uma console Midas é
    encontrada durante o processo de descoberta.

    Nesta implementação inicial o evento contém apenas as
    informações básicas de identificação da console.
    Futuramente será integrado ao Console Driver Framework
    para propagação de eventos, descoberta automática,
    monitoramento da rede e atualização dinâmica do estado
    das consoles disponíveis.
    """

    model: str

    ip_address: str

    serial_number: str = ""

    firmware: str = ""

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

    def has_firmware(self) -> bool:
        """
        Indica se a versão de firmware foi informada.
        """

        return bool(self.firmware)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"model='{self.model}', "
            f"ip='{self.ip_address}', "
            f"serial='{self.serial_number}')"
        )
