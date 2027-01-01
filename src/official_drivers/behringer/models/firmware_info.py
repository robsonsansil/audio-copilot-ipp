"""
Audio Copilot

Official Driver Plugin
Behringer

Firmware information model.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class FirmwareInfo:
    """
    Representa as informações do firmware de uma console
    Behringer.

    Esta classe será utilizada pelo Driver Oficial para
    identificar a versão instalada, validar compatibilidade e
    habilitar funcionalidades específicas conforme o firmware.
    """

    manufacturer: str = "Behringer"

    family: str = "X32"

    model: str = ""

    version: str = ""

    build: str = ""

    release_date: str = ""

    minimum_supported_version: str = ""

    compatible: bool = True

    official: bool = True

    beta: bool = False

    def is_supported(self) -> bool:
        """
        Indica se o firmware é suportado pelo Driver Oficial.
        """

        return self.compatible

    def is_beta(self) -> bool:
        """
        Indica se o firmware é uma versão beta.
        """

        return self.beta

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"model='{self.model}', "
            f"version='{self.version}', "
            f"compatible={self.compatible})"
        )
