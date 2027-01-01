"""
Audio Copilot 
Recommendation Builder

Responsável por construir recomendações de forma padronizada.
"""

from __future__ import annotations

from recommendations.recommendation import Recommendation


class RecommendationBuilder:
    """
    Factory responsável por criar objetos Recommendation.
    """

    @staticmethod
    def build(
        *,
        channel: int,
        channel_name: str,
        item: str,
        current_value: str,
        recommended_value: str,
        reason: str,
        expected_impact: str,
        priority: str = "Normal",
    ) -> Recommendation:
        """
        Cria uma recomendação padronizada.
        """

        return Recommendation(
            channel=channel,
            channel_name=channel_name,
            item=item,
            current_value=current_value,
            recommended_value=recommended_value,
            reason=reason,
            expected_impact=expected_impact,
            priority=priority,
        )


