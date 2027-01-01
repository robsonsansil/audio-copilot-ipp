"""
Audio Copilot 
High Pass Filter

Representa o filtro passa-altas (HPF) de um canal.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class HighPassFilter:
    """
    Representa o filtro passa-altas (HPF).
    """

    enabled: bool = False
    frequency: float = 0.0

    @property
    def is_enabled(self) -> bool:
        """
        Indica se o HPF está habilitado.
        """
        return self.enabled

    @property
    def is_disabled(self) -> bool:
        """
        Indica se o HPF está desabilitado.
        """
        return not self.enabled

    def enable(
        self,
        frequency: float,
    ) -> None:
        """
        Habilita o HPF.
        """
        self.enabled = True
        self.frequency = frequency

    def disable(self) -> None:
        """
        Desabilita o HPF.
        """
        self.enabled = False
        self.frequency = 0.0


