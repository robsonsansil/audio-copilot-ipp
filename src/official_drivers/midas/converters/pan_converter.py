"""
Audio Copilot

Official Driver Plugin
Midas

Pan converter.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class MidasPanConverter:
    """
    Responsável pela conversão dos valores de panorama entre
    a representação utilizada pelo Audio Copilot e aquela
    utilizada pelas consoles Midas.

    Nesta implementação inicial o conversor realiza apenas
    uma conversão linear entre um valor normalizado
    (0.0-1.0) e a posição de panorama da console.
    Futuramente será integrado ao Console Driver Framework
    para suportar curvas específicas, diferentes resoluções
    e características próprias de cada modelo de console
    Midas.
    """

    minimum_pan: float = -100.0

    center_pan: float = 0.0

    maximum_pan: float = 100.0

    def to_console(
        self,
        normalized: float,
    ) -> float:
        """
        Converte um valor normalizado para panorama.
        """

        normalized = max(
            0.0,
            min(1.0, normalized),
        )

        return (
            self.minimum_pan
            + (
                self.maximum_pan
                - self.minimum_pan
            )
            * normalized
        )

    def from_console(
        self,
        pan: float,
    ) -> float:
        """
        Converte um valor de panorama para um valor
        normalizado.
        """

        pan = max(
            self.minimum_pan,
            min(self.maximum_pan, pan),
        )

        return (
            pan
            - self.minimum_pan
        ) / (
            self.maximum_pan
            - self.minimum_pan
        )

    def clamp(
        self,
        pan: float,
    ) -> float:
        """
        Limita um valor de panorama ao intervalo suportado.
        """

        return max(
            self.minimum_pan,
            min(self.maximum_pan, pan),
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"minimum_pan={self.minimum_pan}, "
            f"maximum_pan={self.maximum_pan})"
        )
