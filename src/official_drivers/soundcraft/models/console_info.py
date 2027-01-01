"""
Audio Copilot

Official Driver Plugin
Soundcraft

Console Info.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class ConsoleInfo:
    """
    Representa as informações básicas de uma
    console Soundcraft.

    Nesta primeira implementação a classe apenas
    armazena informações descritivas da console.
    """

    manufacturer: str

    family: str

    model: str

    serial_number: str = ""

    firmware_version: str = ""

    @property
    def identifier(self) -> str:
        """
        Retorna um identificador textual da
        console.
        """
        return (
            f"{self.manufacturer} "
            f"{self.family} "
            f"{self.model}"
        )

    @property
    def has_serial_number(self) -> bool:
        """
        Indica se a console possui número de série
        informado.
        """
        return bool(self.serial_number)

    @property
    def has_firmware(self) -> bool:
        """
        Indica se a versão de firmware foi
        informada.
        """
        return bool(self.firmware_version)

    def reset(self) -> None:
        """
        Reinicia as informações opcionais da
        console.
        """
        self.serial_number = ""
        self.firmware_version = ""

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer}', "
            f"family='{self.family}', "
            f"model='{self.model}')"
        )
