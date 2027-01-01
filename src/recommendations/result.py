"""
Audio Copilot 
Recommendation Result

Resultado produzido pela Recommendation Engine.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from recommendations.recommendation import Recommendation


@dataclass(slots=True)
class RecommendationResult:
    """
    Armazena todas as recomendações
    produzidas pela Recommendation Engine.
    """

    items: list[Recommendation] = field(
        default_factory=list
    )

    def add(
        self,
        recommendation: Recommendation,
    ) -> None:
        """
        Adiciona uma recomendação ao resultado.
        """

        self.items.append(recommendation)

    @property
    def is_empty(self) -> bool:
        """
        Indica se não existem recomendações.
        """

        return len(self.items) == 0

    @property
    def has_items(self) -> bool:
        """
        Indica se existem recomendações.
        """

        return len(self.items) > 0

    def clear(self) -> None:
        """
        Remove todas as recomendações.
        """

        self.items.clear()


