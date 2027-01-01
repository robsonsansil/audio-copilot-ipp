"""
Audio Copilot

Official Driver Plugin
Behringer

Gain converter.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class BehringerGainConverter:
    """
    Responsável pela conversão entre o ganho utilizado pelo
    Audio Copilot e o formato nativo das consoles Behringer.

    Nesta implementação inicial não existe qualquer conversão
    específica. Os valores são apenas normalizados para float.
    """

    minimum_gain: float = -12.0

    maximum_gain: float = 60.0

    default_gain: float = 0.0

    def to_native(
        self,
        gain: float,
    ) -> float:
        """
        Converte um ganho do Audio Copilot para o formato
        utilizado pela console Behringer.
        """

        return self.clamp(float(gain))

    def from_native(
        self,
        gain: float,
    ) -> float:
        """
        Converte um ganho da console Behringer para o formato
        utilizado pelo Audio Copilot.
        """

        return self.clamp(float(gain))

    def clamp(
        self,
        gain: float,
    ) -> float:
        """
        Limita o ganho ao intervalo suportado.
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
