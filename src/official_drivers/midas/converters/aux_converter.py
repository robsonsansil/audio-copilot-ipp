"""
Audio Copilot

Official Driver Plugin
Midas

Aux converter.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class MidasAuxConverter:
    """
    Responsável pela conversão dos níveis de envio AUX entre
    a representação utilizada pelo Audio Copilot e aquela
    utilizada pelas consoles Midas.

    Nesta implementação inicial o conversor realiza apenas
    uma conversão linear entre um valor normalizado
    (0.0-1.0) e um nível em decibéis. Futuramente será
    integrado ao Console Driver Framework para suportar
    curvas específicas, diferentes resoluções e
    características próprias de cada modelo de console
    Midas.
    """

    minimum_level: float = -90.0

    maximum_level: float = 10.0

    def to_console(
        self,
        normalized: float,
    ) -> float:
        """
        Converte um valor normalizado para nível em dB.
        """

        normalized = max(
            0.0,
            min(1.0, normalized),
        )

        return (
            self.minimum_level
            + (
                self.maximum_level
                - self.minimum_level
            )
            * normalized
        )

    def from_console(
        self,
        level: float,
    ) -> float:
        """
        Converte um nível em dB para um valor normalizado.
        """

        level = max(
            self.minimum_level,
            min(self.maximum_level, level),
        )

        return (
            level
            - self.minimum_level
        ) / (
            self.maximum_level
            - self.minimum_level
        )

    def clamp(
        self,
        level: float,
    ) -> float:
        """
        Limita um nível ao intervalo suportado.
        """

        return max(
            self.minimum_level,
            min(self.maximum_level, level),
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"minimum_level={self.minimum_level}, "
            f"maximum_level={self.maximum_level})"
        )
