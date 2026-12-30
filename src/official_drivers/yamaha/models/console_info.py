"""
Audio Copilot

Official Driver Plugin
Yamaha

Console information model.
"""

from dataclasses import dataclass

from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)


@dataclass(slots=True, frozen=True)
class ConsoleInfo:
    """
    Modelo contendo informaÃ§Ãµes bÃ¡sicas de uma console Yamaha.

    Nesta implementaÃ§Ã£o inicial esta classe atua apenas como
    um contÃªiner de informaÃ§Ãµes da console.

    Futuramente poderÃ¡ armazenar informaÃ§Ãµes adicionais,
    como nÃºmero de sÃ©rie, firmware, capacidades, protocolos,
    licenÃ§as, estado operacional e demais metadados.
    """

    manufacturer: str = MANUFACTURER
    family: str = ""
    model: str = ""
    firmware_version: str = ""
    serial_number: str = ""
    hostname: str = ""
    ip_address: str = ""

    @property
    def identified(self) -> bool:
        """
        Indica se a console foi identificada.
        """

        return bool(self.model)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer}', "
            f"family='{self.family}', "
            f"model='{self.model}')"
        )


