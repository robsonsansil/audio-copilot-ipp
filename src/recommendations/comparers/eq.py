"""
Audio Copilot 
EQ Comparer

Compara a configuração atual do Equalizador com a
configuração recomendada para o tipo do canal.
"""

from __future__ import annotations

from audio.mixer import Mixer

from recommendations.builder import RecommendationBuilder
from recommendations.registry import RecommendationRegistry
from recommendations.result import RecommendationResult


class EQComparer:
    """
    Compara a configuração do Equalizador dos canais.
    """

    def execute(
        self,
        mixer: Mixer,
        result: RecommendationResult,
    ) -> None:
        """
        Executa a comparação dos Equalizadores.
        """

        for channel in mixer.channels:

            profile = RecommendationRegistry.get(
                channel.type
            )

            #
            # Equalizador habilitado/desabilitado
            #
            if (
                channel.eq.enabled
                != profile.eq_enabled
            ):

                result.add(
                    RecommendationBuilder.build(
                        channel=channel.index,
                        channel_name=channel.name,
                        item="Equalizador",
                        current_value=(
                            "Habilitado"
                            if channel.eq.enabled
                            else "Desabilitado"
                        ),
                        recommended_value=(
                            "Habilitado"
                            if profile.eq_enabled
                            else "Desabilitado"
                        ),
                        reason=(
                            "O estado do Equalizador difere "
                            "do perfil recomendado."
                        ),
                        expected_impact=(
                            "Melhor resposta tonal do canal."
                        ),
                    )
                )

            #
            # Demais parâmetros do EQ
            #
            # Nesta Sprint (I-084) apenas verificamos se o
            # Equalizador está habilitado ou desabilitado.
            # A comparação detalhada das bandas (Low, Mid,
            # High, Gain, Frequency e Q) será implementada
            # em uma Sprint específica.


