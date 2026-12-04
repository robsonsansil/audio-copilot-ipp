"""
Audio Copilot IPP

Engine responsável por gerar
recomendações inteligentes
baseadas nos desvios encontrados.
"""

from equalization_diagnostic.recommendation import (
    EqualizationRecommendation,
)


class IntelligentRecommendationEngine:
    """
    Gera recomendações inteligentes
    a partir das comparações realizadas.
    """

    def generate(
        self,
        gain_ok: bool = True,
        frequency_ok: bool = True,
        q_ok: bool = True,
        hpf_ok: bool = True,
        lpf_ok: bool = True,
    ) -> list[EqualizationRecommendation]:
        """
        Gera uma lista de recomendações.
        """

        recommendations = []

        if not gain_ok:
            recommendations.append(
                EqualizationRecommendation.ADJUST_LOW_GAIN
            )

        if not frequency_ok:
            recommendations.append(
                EqualizationRecommendation.ADJUST_LOW_FREQUENCY
            )

        if not q_ok:
            recommendations.append(
                EqualizationRecommendation.ADJUST_LOW_Q
            )

        if not hpf_ok:
            recommendations.append(
                EqualizationRecommendation.ENABLE_HPF
            )

        if not lpf_ok:
            recommendations.append(
                EqualizationRecommendation.ENABLE_LPF
            )

        if not recommendations:
            recommendations.append(
                EqualizationRecommendation.NONE
            )

        return recommendations