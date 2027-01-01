"""
Audio Copilot 
Phantom Comparer

Compara a configuração atual do Phantom Power com a
configuração recomendada para o tipo do canal.
"""

from __future__ import annotations

from audio.mixer import Mixer

from recommendations.builder import RecommendationBuilder
from recommendations.registry import RecommendationRegistry
from recommendations.result import RecommendationResult


class PhantomComparer:
    """
    Compara a configuração do Phantom Power dos canais.
    """

    def execute(
        self,
        mixer: Mixer,
        result: RecommendationResult,
    ) -> None:
        """
        Executa a comparação do Phantom Power.
        """

        for channel in mixer.channels:

            profile = RecommendationRegistry.get(
                channel.type
            )

            #
            # Phantom habilitado/desabilitado
            #
            if (
                channel.phantom.enabled
                != profile.phantom_enabled
            ):

                result.add(
                    RecommendationBuilder.build(
                        channel=channel.index,
                        channel_name=channel.name,
                        item="Phantom Power",
                        current_value=(
                            "Habilitado"
                            if channel.phantom.enabled
                            else "Desabilitado"
                        ),
                        recommended_value=(
                            "Habilitado"
                            if profile.phantom_enabled
                            else "Desabilitado"
                        ),
                        reason=(
                            "O estado do Phantom Power "
                            "difere do perfil recomendado."
                        ),
                        expected_impact=(
                            "Garantir alimentação correta "
                            "para microfones condensadores "
                            "e equipamentos ativos."
                        ),
                    )
                )


