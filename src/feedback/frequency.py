"""
Audio Copilot 
Feedback Frequency

Representa uma frequência crítica de microfonia.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Frequency:
    """
    Representa uma frequência em Hertz.
    """

    hertz: float

    @property
    def label(self) -> str:
        """
        Retorna a frequência formatada.
        """

        if self.hertz < 1000:
            if float(self.hertz).is_integer():
                return f"{int(self.hertz)} Hz"

            return f"{self.hertz:g} Hz"

        return f"{self.hertz / 1000:.1f} kHz"

    def __str__(self) -> str:
        """
        Representação textual.
        """

        return self.label


