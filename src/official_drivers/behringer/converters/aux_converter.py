"""
Audio Copilot

Official Driver Plugin
Behringer

Aux converter.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class BehringerAuxConverter:
    """
    Responsável pela conversão dos níveis de envio AUX
    utilizados pelo Audio Copilot para o formato nativo das
    consoles Behringer.

    Nesta implementação inicial os valores são apenas
    normalizados e limitados à faixa suportada.
    """

    minimum_level: float = float("-inf")

    maximum_level: float = 10.0

    default_level: float = 0.0

    def to_native(
        self,
        level: float,
    ) -> float:
        """
        Converte um nível AUX do Audio Copilot para o formato
        utilizado pela console Behringer.
        """

        return self.clamp(float(level))

    def from_native(
        self,
        level: float,
    ) -> float:
        """
        Converte um nível AUX da console Behringer para o
        formato utilizado pelo Audio Copilot.
        """

        return self.clamp(float(level))

    def clamp(
        self,
        level: float,
    ) -> float:
        """
        Limita o nível AUX à faixa suportada.
        """

        if level > self.maximum_level:
            return self.maximum_level

        return level

    def is_valid(
        self,
        level: float,
    ) -> bool:
        """
        Verifica se o nível AUX está dentro da faixa suportada.
        """

        return level <= self.maximum_level
