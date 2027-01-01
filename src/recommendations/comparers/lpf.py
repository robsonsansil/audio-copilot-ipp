"""
Audio Copilot 
LPF Comparer

Compara a configuração atual do LPF com a
configuração recomendada para o tipo do canal.
"""

from __future__ import annotations

from audio.mixer import Mixer

from recommendations.builder import RecommendationBuilder
from recommendations.registry import RecommendationRegistry
from recommendations.result import RecommendationResult


class LPFComparer:
    """
    Compara a configuração do LPF dos canais.
    """

    def execute(
        self,
        mixer: Mixer,
        result: RecommendationResult,
    ) -> None:
        """
        Executa a comparação dos LPFs.
        """

        for channel in mixer.channels:

            profile = RecommendationRegistry.get(
                channel.type
            )

            #
            # LPF habilitado/desabilitado
            #
            if (
                channel.lpf.enabled
                != profile.lpf_enabled
            ):

                result.add(
                    RecommendationBuilder.build(
                        channel=channel.index,
                        channel_name=channel.name,
                        item="LPF",
                        current_value=(
                            "Habilitado"
                            if channel.lpf.enabled
                            else "Desabilitado"
                        ),
                        recommended_value=(
                            "Habilitado"
                            if profile.lpf_enabled
                            else "Desabilitado"
                        ),
                        reason=(
                            "O estado do LPF difere do "
                            "perfil recomendado."
                        ),
                        expected_impact=(
                            "Melhor controle das altas "
                            "frequências."
                        ),
                    )
                )

            #
            # Frequência
            #
            if (
                profile.lpf_enabled
                and profile.lpf_frequency is not None
                and abs(
                    channel.lpf.frequency
                    - profile.lpf_frequency
                )
                > 0.5
            ):

                result.add(
                    RecommendationBuilder.build(
                        channel=channel.index,
                        channel_name=channel.name,
                        item="LPF",
                        current_value=(
                            f"{channel.lpf.frequency:.0f} Hz"
                        ),
                        recommended_value=(
                            f"{profile.lpf_frequency:.0f} Hz"
                        ),
                        reason=(
                            "A frequência do LPF difere da "
                            "configuração recomendada."
                        ),
                        expected_impact=(
                            "Melhor controle das altas "
                            "frequências."
                        ),
                    )
                )


