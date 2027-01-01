"""
Audio Copilot 
Low Pass Filter

Representa o filtro passa-baixas (LPF) de um canal.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class LowPassFilter:
    """
    Representa o filtro passa-baixas (LPF).
    """

    enabled: bool = False
    frequency: float = 22000.0

    @property
    def is_enabled(self) -> bool:
        """
        Indica se o LPF está habilitado.
        """
        return self.enabled

    @property
    def is_disabled(self) -> bool:
        """
        Indica se o LPF está desabilitado.
        """
        return not self.enabled

    def enable(
        self,
        frequency: float,
    ) -> None:
        """
        Habilita o LPF.
        """
        self.enabled = True
        self.frequency = frequency

    def disable(self) -> None:
        """
        Desabilita o LPF.
        """
        self.enabled = False
        self.frequency = 22000.0


