"""
Audio Copilot

Official Driver Plugin
Soundcraft

Vi7000.
"""

from dataclasses import dataclass

from ..common.vi_base import ViBase
from ..models.console_info import ConsoleInfo


@dataclass(slots=True)
class Vi7000(ViBase):
    """
    Representa a console Soundcraft Vi7000.

    Nesta primeira implementação a classe apenas
    especializa a família Vi para o modelo
    Vi7000.
    """

    console_info: ConsoleInfo

    @property
    def identifier(self) -> str:
        """
        Retorna um identificador textual da
        console.
        """
        return self.console_info.identifier

    @property
    def channels(self) -> int:
        """
        Retorna a quantidade de canais da console.

        Nesta implementação inicial utiliza-se um
        valor fixo apenas para identificação do
        modelo.
        """
        return 128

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
