from dataclasses import dataclass

from ai.enums.recommendation_type import RecommendationType


@dataclass
class Recommendation:
    """
    Representa uma recomendação produzida pela Engine.
    """

    title: str
    description: str
    recommendation_type: RecommendationType
    impact: str = ""

    def __str__(self) -> str:
        return f"{self.title}"


