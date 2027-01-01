"""
Audio Copilot 

Motor inteligente de recomendações.

Converte os problemas encontrados
durante a análise em recomendações
para correção da equalização.
"""

from equalization_diagnostic.recommendation import (
    EqualizationRecommendation,
)


class IntelligentRecommendationEngine:
    """
    Gera recomendações a partir
    dos problemas encontrados
    pelo diagnóstico.
    """

    def _extract_recommendation(
        self,
        issue,
    ):
        """
        Obtém a recomendação
        de um problema.
        """

        return issue.recommendation

    def _add_recommendation(
        self,
        recommendations: list,
        recommendation,
    ) -> None:
        """
        Adiciona uma recomendação
        caso ela seja válida e
        ainda não exista.
        """

        if (
            recommendation
            == EqualizationRecommendation.NONE
        ):
            return

        if recommendation not in recommendations:
            recommendations.append(
                recommendation
            )

    def _ensure_default(
        self,
        recommendations: list,
    ) -> None:
        """
        Garante que exista pelo menos
        uma recomendação.
        """

        if not recommendations:
            recommendations.append(
                EqualizationRecommendation.NONE
            )

    def generate(
        self,
        issues: list | None = None,
    ) -> list:
        """
        Gera recomendações com base
        na lista de problemas.

        Parameters
        ----------
        issues:
            Lista de objetos Issue
            retornados pelo
            EqualizationAnalyzer.

        Returns
        -------
        list
            Lista de recomendações.
        """

        if issues is None:
            issues = []

        recommendations = []

        for issue in issues:

            recommendation = (
                self._extract_recommendation(
                    issue,
                )
            )

            self._add_recommendation(
                recommendations,
                recommendation,
            )

        self._ensure_default(
            recommendations,
        )

        return recommendations

