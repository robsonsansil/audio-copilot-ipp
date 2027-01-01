"""
Audio Copilot 
Gate Comparer

Compara a configuração atual do Gate com a
configuração recomendada para o tipo do canal.
"""

from __future__ import annotations

from audio.mixer import Mixer

from recommendations.builder import RecommendationBuilder
from recommendations.registry import RecommendationRegistry
from recommendations.result import RecommendationResult


class GateComparer:
    """
    Compara a configuração do Gate dos canais.
    """

    def execute(
        self,
        mixer: Mixer,
        result: RecommendationResult,
    ) -> None:
        """
        Executa a comparação dos Gates.
        """

        for channel in mixer.channels:

            profile = RecommendationRegistry.get(
                channel.type
            )

            #
            # Gate habilitado/desabilitado
            #
            if (
                channel.gate.enabled
                != profile.gate_enabled
            ):

                result.add(
                    RecommendationBuilder.build(
                        channel=channel.index,
                        channel_name=channel.name,
                        item="Gate",
                        current_value=(
                            "Habilitado"
                            if channel.gate.enabled
                            else "Desabilitado"
                        ),
                        recommended_value=(
                            "Habilitado"
                            if profile.gate_enabled
                            else "Desabilitado"
                        ),
                        reason=(
                            "O estado do Gate difere "
                            "do perfil recomendado."
                        ),
                        expected_impact=(
                            "Melhor controle de ruídos "
                            "e vazamentos."
                        ),
                    )
                )

            #
            # Demais parâmetros do Gate
            #
            # Nesta Sprint (I-084) apenas verificamos se o
            # Gate está habilitado ou desabilitado.
            # A comparação detalhada de Threshold, Attack,
            # Hold e Release será implementada em uma
            # Sprint específica.


