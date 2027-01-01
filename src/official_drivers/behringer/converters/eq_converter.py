"""
Audio Copilot

Official Driver Plugin
Behringer

EQ converter.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class BehringerEQConverter:
    """
    Responsável pela conversão dos parâmetros de equalização
    utilizados pelo Audio Copilot para o formato nativo das
    consoles Behringer.

    Nesta implementação inicial os valores são apenas
    normalizados e limitados à faixa suportada.
    """

    minimum_gain: float = -15.0

    maximum_gain: float = 15.0

    default_gain: float = 0.0

    def to_native(
        self,
        gain: float,
    ) -> float:
        """
        Converte o ganho do EQ para o formato nativo da
        console Behringer.
        """

        return self.clamp(float(gain))

    def from_native(
        self,
        gain: float,
    ) -> float:
        """
        Converte o ganho do EQ da console para o formato
        utilizado pelo Audio Copilot.
        """

        return self.clamp(float(gain))

    def clamp(
        self,
        gain: float,
    ) -> float:
        """
        Limita o ganho à faixa suportada.
        """

        if gain < self.minimum_gain:
            return self.minimum_gain

        if gain > self.maximum_gain:
            return self.maximum_gain

        return gain

    def is_valid(
        self,
        gain: float,
    ) -> bool:
        """
        Verifica se o ganho está dentro da faixa suportada.
        """

        return (
            self.minimum_gain
            <= gain
            <= self.maximum_gain
        )
