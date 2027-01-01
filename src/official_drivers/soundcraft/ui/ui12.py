"""
Audio Copilot

Official Driver Plugin
Soundcraft

UI12.
"""

from dataclasses import dataclass

from ..common.ui_base import UIBase
from ..models.console_info import ConsoleInfo


@dataclass(slots=True)
class UI12(UIBase):
    """
    Representa a console Soundcraft UI12.

    Nesta primeira implementação a classe apenas
    especializa a família UI para o modelo UI12.
    """

    console_info: ConsoleInfo

    @property
    def channels(self) -> int:
        """
        Retorna a quantidade de canais da console.
        """
        return 12

    @property
    def identifier(self) -> str:
        """
        Retorna um identificador textual da
        console.
        """
        return self.console_info.identifier

    def reset(self) -> None:
        """
        Reinicia completamente o estado da
        console.
        """
        super().reset()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"identifier='{self.identifier}', "
            f"connected={self.connected})"
        )
