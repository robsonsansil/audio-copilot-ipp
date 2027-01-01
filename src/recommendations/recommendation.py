"""
Audio Copilot 
Recommendation

Representa uma recomendação gerada pelo
Motor de Recomendações.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Recommendation:
    """
    Representa uma recomendação para um canal.
    """

    channel: int

    channel_name: str

    item: str

    current_value: str

    recommended_value: str

    reason: str

    expected_impact: str

    priority: str = "Normal"

    @property
    def label(self) -> str:
        """
        Retorna uma identificação amigável.
        """

        return (
            f"CH {self.channel:02d} - "
            f"{self.channel_name}"
        )

    @property
    def summary(self) -> str:
        """
        Retorna um resumo da recomendação.
        """

        return (
            f"{self.item}: "
            f"{self.current_value} → "
            f"{self.recommended_value}"
        )


