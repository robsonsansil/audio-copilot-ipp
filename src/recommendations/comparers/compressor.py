"""
Audio Copilot 
Compressor Comparer

Compara a configuração atual do Compressor com a
configuração recomendada para o tipo do canal.
"""

from __future__ import annotations

from audio.mixer import Mixer

from recommendations.builder import RecommendationBuilder
from recommendations.registry import RecommendationRegistry
from recommendations.result import RecommendationResult


class CompressorComparer:
    """
    Compara a configuração do Compressor dos canais.
    """

    def execute(
        self,
        mixer: Mixer,
        result: RecommendationResult,
    ) -> None:
        """
        Executa a comparação dos Compressores.
        """

        for channel in mixer.channels:

            profile = RecommendationRegistry.get(
                channel.type
            )

            #
            # Compressor habilitado/desabilitado
            #
            if (
                channel.compressor.enabled
                != profile.compressor_enabled
            ):

                result.add(
                    RecommendationBuilder.build(
                        channel=channel.index,
                        channel_name=channel.name,
                        item="Compressor",
                        current_value=(
                            "Habilitado"
                            if channel.compressor.enabled
                            else "Desabilitado"
                        ),
                        recommended_value=(
                            "Habilitado"
                            if profile.compressor_enabled
                            else "Desabilitado"
                        ),
                        reason=(
                            "O estado do Compressor difere "
                            "do perfil recomendado."
                        ),
                        expected_impact=(
                            "Melhor controle da dinâmica "
                            "do canal."
                        ),
                    )
                )

            #
            # Demais parâmetros do Compressor
            #
            # Nesta Sprint (I-084) apenas verificamos se o
            # Compressor está habilitado ou desabilitado.
            # A comparação detalhada de Threshold, Ratio,
            # Attack, Release, Knee e Makeup Gain será
            # implementada em uma Sprint específica.


