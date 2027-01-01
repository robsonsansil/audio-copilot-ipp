"""
Audio Copilot

Official Driver Plugin
Midas

Gain converter.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class MidasGainConverter:
    """
    Responsável pela conversão de valores de ganho entre a
    representação utilizada pelo Audio Copilot e aquela
    utilizada pelas consoles Midas.

    Nesta implementação inicial o conversor realiza apenas
    uma conversão linear entre um valor normalizado
    (0.0-1.0) e um ganho em decibéis. Futuramente será
    integrado ao Console Driver Framework para suportar
    curvas específicas de cada modelo de console,
    calibração automática e diferentes resoluções de ganho.
    """

    minimum_gain: float = -12.0

    maximum_gain: float = 60.0

    def to_console(
        self,
        normalized: float,
    ) -> float:
        """
        Converte um valor normalizado para ganho em dB.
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
        Converte um ganho em dB para valor normalizado.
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
        Limita um valor de ganho ao intervalo suportado.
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
