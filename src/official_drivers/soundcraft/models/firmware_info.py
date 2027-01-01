"""
Audio Copilot

Official Driver Plugin
Soundcraft

Firmware Info.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class FirmwareInfo:
    """
    Representa as informações de firmware de uma
    console Soundcraft.

    Nesta primeira implementação a classe apenas
    armazena informações descritivas do firmware.
    """

    version: str

    build: str = ""

    release_date: str = ""

    @property
    def has_build(self) -> bool:
        """
        Indica se existe informação de build.
        """
        return bool(self.build)

    @property
    def has_release_date(self) -> bool:
        """
        Indica se existe informação da data de
        lançamento.
        """
        return bool(self.release_date)

    @property
    def identifier(self) -> str:
        """
        Retorna um identificador do firmware.
        """
        if self.build:
            return f"{self.version} ({self.build})"

        return self.version

    def reset(self) -> None:
        """
        Reinicia as informações opcionais do
        firmware.
        """
        self.build = ""
        self.release_date = ""

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"version='{self.version}', "
            f"build='{self.build}')"
        )
