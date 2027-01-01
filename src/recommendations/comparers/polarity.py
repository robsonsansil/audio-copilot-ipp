"""
Audio Copilot 
Polarity Comparer

Compara a configuração atual da polaridade com a
configuração recomendada para o tipo do canal.
"""

from __future__ import annotations

from audio.mixer import Mixer

from recommendations.builder import RecommendationBuilder
from recommendations.registry import RecommendationRegistry
from recommendations.result import RecommendationResult


class PolarityComparer:
    """
    Compara a configuração de polaridade dos canais.
    """

    def execute(
        self,
        mixer: Mixer,
        result: RecommendationResult,
    ) -> None:
        """
        Executa a comparação da polaridade.
        """

        for channel in mixer.channels:

            profile = RecommendationRegistry.get(
                channel.type
            )

            #
            # Polaridade
            #
            if (
                channel.polarity_inverted
                != profile.polarity_inverted
            ):

                result.add(
                    RecommendationBuilder.build(
                        channel=channel.index,
                        channel_name=channel.name,
                        item="Polaridade",
                        current_value=(
                            "Invertida"
                            if channel.polarity_inverted
                            else "Normal"
                        ),
                        recommended_value=(
                            "Invertida"
                            if profile.polarity_inverted
                            else "Normal"
                        ),
                        reason=(
                            "A configuração de polaridade "
                            "difere do perfil recomendado."
                        ),
                        expected_impact=(
                            "Melhor coerência de fase entre "
                            "os sinais e redução de "
                            "cancelamentos."
                        ),
                    )
                )


