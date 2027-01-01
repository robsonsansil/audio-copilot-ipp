"""
Audio Copilot 
Phantom Rule

Verifica se o Phantom Power dos canais está de acordo
com o perfil de recomendação.
"""

from __future__ import annotations

from checklist.rules.mixer_rule import MixerRule
from recommendations.registry import RecommendationRegistry


class PhantomRule(MixerRule):
    """
    Valida o Phantom Power dos canais.
    """

    @property
    def name(self) -> str:
        return "Phantom Power"

    def validate(self) -> None:
        """
        Executa a validação do Phantom Power.
        """

        for channel in self.channels:

            profile = RecommendationRegistry.get(channel.type)

            if channel.phantom.enabled != profile.phantom_enabled:

                state = (
                    "habilitado"
                    if profile.phantom_enabled
                    else "desabilitado"
                )

                self.add_warning(
                    title="Phantom Power",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) deveria estar "
                        f"com o Phantom Power {state}."
                    ),
                    recommendation=(
                        f"Ajuste o Phantom Power para {state}."
                    ),
                    channel=channel.index,
                )

        if (
            not self.result.has_errors
            and
            not self.result.has_warnings
        ):
            self.add_success(
                title="Phantom Power",
                description=(
                    "Todos os canais estão com o "
                    "Phantom Power configurado corretamente."
                ),
            )


