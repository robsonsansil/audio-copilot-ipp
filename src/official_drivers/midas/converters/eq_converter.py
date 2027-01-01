"""
Audio Copilot

Official Driver Plugin
Midas

EQ converter.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class MidasEqConverter:
    """
    Responsável pela conversão dos parâmetros de EQ entre a
    representação utilizada pelo Audio Copilot e aquela
    utilizada pelas consoles Midas.

    Nesta implementação inicial o conversor realiza apenas
    conversões lineares dos valores de ganho das bandas de
    equalização. Futuramente será integrado ao Console
    Driver Framework para suportar curvas específicas,
    diferentes tipos de filtros, resoluções distintas e
    características próprias de cada modelo de console
    Midas.
    """

    minimum_gain: float = -15.0

    maximum_gain: float = 15.0

    def to_console(
        self,
        normalized: float,
    ) -> float:
        """
        Converte um valor normalizado (0.0-1.0) para ganho
        em decibéis.
        """

        normalized = max(
            0.0,
            min(1.0, normalized),
        )

        return (
            self.minimum_gain
            + (
                self.maximum_gain
                - self.minimum_gain
            )
            * normalized
        )

    def from_console(
        self,
        gain: float,
    ) -> float:
        """
        Converte um ganho em decibéis para um valor
        normalizado (0.0-1.0).
        """

        gain = max(
            self.minimum_gain,
            min(self.maximum_gain, gain),
        )

        return (
            gain
            - self.minimum_gain
        ) / (
            self.maximum_gain
            - self.minimum_gain
        )

    def clamp(
        self,
        gain: float,
    ) -> float:
        """
        Limita o ganho ao intervalo suportado.
        """

        return max(
            self.minimum_gain,
            min(self.maximum_gain, gain),
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"minimum_gain={self.minimum_gain}, "
            f"maximum_gain={self.maximum_gain})"
        )
