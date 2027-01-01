"""
Audio Copilot 
LPF Rule

Verifica se o Low Pass Filter (LPF) dos canais está de acordo
com o perfil de recomendação.
"""

from __future__ import annotations

from checklist.rules.mixer_rule import MixerRule
from recommendations.registry import RecommendationRegistry


class LpfRule(MixerRule):
    """
    Valida o Low Pass Filter (LPF) dos canais.
    """

    @property
    def name(self) -> str:
        return "Low Pass Filter"

    def validate(self) -> None:

        for channel in self.channels:

            profile = RecommendationRegistry.get(channel.type)

            #
            # LPF habilitado
            #
            if channel.lpf.enabled != profile.lpf_enabled:

                state = (
                    "habilitado"
                    if profile.lpf_enabled
                    else "desabilitado"
                )

                self.add_warning(
                    title="Configuração de LPF",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) deveria estar "
                        f"com o LPF {state}."
                    ),
                    recommendation=(
                        f"Ajuste o LPF para {state}."
                    ),
                    channel=channel.index,
                )

                continue

            #
            # Frequência do LPF
            #
            if (
                profile.lpf_enabled
                and
                profile.lpf_frequency is not None
                and
                channel.lpf.frequency != profile.lpf_frequency
            ):

                self.add_warning(
                    title="Frequência do LPF",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) está com o LPF em "
                        f"{channel.lpf.frequency:.1f} Hz."
                    ),
                    recommendation=(
                        f"Configure o LPF para "
                        f"{profile.lpf_frequency:.1f} Hz."
                    ),
                    channel=channel.index,
                )

        if (
            not self.result.has_errors
            and
            not self.result.has_warnings
        ):
            self.add_success(
                title="Low Pass Filter",
                description=(
                    "Todos os canais estão com o LPF "
                    "configurado corretamente."
                ),
            )


