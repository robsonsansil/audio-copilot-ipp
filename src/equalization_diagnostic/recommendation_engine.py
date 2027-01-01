"""
Audio Copilot 

Engine responsável por fornecer recomendações
para o diagnóstico de equalização.
"""

from equalization_diagnostic.recommendation import (
    EqualizationRecommendation,
)


class RecommendationEngine:
    """
    Responsável por gerar recomendações de
    equalização.
    """

    def get_recommendation(
        self,
        recommendation: EqualizationRecommendation,
    ) -> str:
        """
        Retorna o texto da recomendação
        informada.
        """

        return recommendation.value

