"""
Audio Copilot

Official Driver Plugin
Soundcraft

Si Expression.
"""

from dataclasses import dataclass

from ..common.si_base import SIBase
from ..models.console_info import ConsoleInfo


@dataclass(slots=True)
class SIExpression(SIBase):
    """
    Representa a console Soundcraft
    Si Expression.

    Nesta primeira implementação a classe apenas
    especializa a família Si para o modelo
    Si Expression.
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
        return 66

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
