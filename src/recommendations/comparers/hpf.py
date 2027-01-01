"""
Audio Copilot 
HPF Comparer

Compara a configuração atual do HPF com a
configuração recomendada para o tipo do canal.
"""

from __future__ import annotations

from audio.mixer import Mixer

from recommendations.builder import RecommendationBuilder
from recommendations.registry import RecommendationRegistry
from recommendations.result import RecommendationResult


class HPFComparer:
    """
    Compara a configuração do HPF dos canais.
    """

    def execute(
        self,
        mixer: Mixer,
        result: RecommendationResult,
    ) -> None:
        """
        Executa a comparação dos HPFs.
        """

        for channel in mixer.channels:

            profile = RecommendationRegistry.get(
                channel.type
            )

            #
            # HPF habilitado/desabilitado
            #
            if (
                channel.hpf.enabled
                != profile.hpf_enabled
            ):

                result.add(
                    RecommendationBuilder.build(
                        channel=channel.index,
                        channel_name=channel.name,
                        item="HPF",
                        current_value=(
                            "Habilitado"
                            if channel.hpf.enabled
                            else "Desabilitado"
                        ),
                        recommended_value=(
                            "Habilitado"
                            if profile.hpf_enabled
                            else "Desabilitado"
                        ),
                        reason=(
                            "O estado do HPF difere do "
                            "perfil recomendado."
                        ),
                        expected_impact=(
                            "Melhor adequação da resposta "
                            "em frequência."
                        ),
                    )
                )

            #
            # Frequência
            #
            if (
                profile.hpf_enabled
                and profile.hpf_frequency is not None
                and abs(
                    channel.hpf.frequency
                    - profile.hpf_frequency
                )
                > 0.5
            ):

                result.add(
                    RecommendationBuilder.build(
                        channel=channel.index,
                        channel_name=channel.name,
                        item="HPF",
                        current_value=(
                            f"{channel.hpf.frequency:.0f} Hz"
                        ),
                        recommended_value=(
                            f"{profile.hpf_frequency:.0f} Hz"
                        ),
                        reason=(
                            "A frequência do HPF difere da "
                            "configuração recomendada."
                        ),
                        expected_impact=(
                            "Melhor controle dos graves "
                            "indesejados."
                        ),
                    )
                )


