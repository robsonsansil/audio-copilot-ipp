"""
Audio Copilot

Official Driver Plugin
Behringer

Pan converter.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class BehringerPanConverter:
    """
    Responsável pela conversão do panorama (PAN) utilizado
    pelo Audio Copilot para o formato nativo das consoles
    Behringer.

    Nesta implementação inicial os valores são apenas
    normalizados e limitados à faixa suportada.
    """

    minimum_pan: float = -100.0

    maximum_pan: float = 100.0

    center_pan: float = 0.0

    def to_native(
        self,
        pan: float,
    ) -> float:
        """
        Converte o PAN do Audio Copilot para o formato
        utilizado pela console Behringer.
        """

        return self.clamp(float(pan))

    def from_native(
        self,
        pan: float,
    ) -> float:
        """
        Converte o PAN da console Behringer para o formato
        utilizado pelo Audio Copilot.
        """

        return self.clamp(float(pan))

    def clamp(
        self,
        pan: float,
    ) -> float:
        """
        Limita o PAN ao intervalo suportado.
        """

        if pan < self.minimum_pan:
            return self.minimum_pan

        if pan > self.maximum_pan:
            return self.maximum_pan

        return pan

    def is_valid(
        self,
        pan: float,
    ) -> bool:
        """
        Verifica se o PAN está dentro da faixa suportada.
        """

        return (
            self.minimum_pan
            <= pan
            <= self.maximum_pan
        )

    def is_center(
        self,
        pan: float,
    ) -> bool:
        """
        Verifica se o PAN está centralizado.
        """

        return self.clamp(pan) == self.center_pan
