"""
Audio Copilot

Official Driver Plugin
Midas

Mute converter.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class MidasMuteConverter:
    """
    Responsável pela conversão do estado de mute entre a
    representação utilizada pelo Audio Copilot e aquela
    utilizada pelas consoles Midas.

    Nesta implementação inicial o conversor realiza apenas
    conversões simples entre valores booleanos e inteiros.
    Futuramente será integrado ao Console Driver Framework
    para suportar diferentes representações utilizadas pelos
    diversos modelos de consoles Midas.
    """

    muted_value: int = 1

    unmuted_value: int = 0

    def to_console(
        self,
        muted: bool,
    ) -> int:
        """
        Converte um estado lógico para o formato utilizado
        pela console.
        """

        if muted:
            return self.muted_value

        return self.unmuted_value

    def from_console(
        self,
        value: int,
    ) -> bool:
        """
        Converte um valor da console para um estado lógico.
        """

        return value == self.muted_value

    def toggle(
        self,
        muted: bool,
    ) -> bool:
        """
        Inverte o estado de mute.
        """

        return not muted

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"muted_value={self.muted_value}, "
            f"unmuted_value={self.unmuted_value})"
        )
