"""
Audio Copilot

Official Driver Plugin
Behringer

Console information model.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class ConsoleInfo:
    """
    Representa as informações básicas de uma console Behringer.

    Esta classe é utilizada durante o processo de descoberta
    (discovery) e gerenciamento de conexões.
    """

    manufacturer: str = "Behringer"

    family: str = "X32"

    model: str = ""

    ip_address: str = ""

    mac_address: str = ""

    serial_number: str = ""

    firmware: str = ""

    port: int = 10023

    online: bool = False

    discovered: bool = False

    nickname: str = ""

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"model='{self.model}', "
            f"ip='{self.ip_address}', "
            f"online={self.online})"
        )
