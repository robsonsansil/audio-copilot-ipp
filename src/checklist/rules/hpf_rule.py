"""
Audio Copilot 
HPF Rule

Verifica se o High Pass Filter (HPF) dos canais está de acordo
com o perfil de recomendação.
"""

from __future__ import annotations

from checklist.rules.mixer_rule import MixerRule
from recommendations.registry import RecommendationRegistry


class HpfRule(MixerRule):
    """
    Valida o High Pass Filter (HPF) dos canais.
    """

    @property
    def name(self) -> str:
        return "High Pass Filter"

    def validate(self) -> None:
        """
        Executa a validação do HPF.
        """

        for channel in self.channels:

            profile = RecommendationRegistry.get(channel.type)

            #
            # HPF habilitado
            #
            if channel.hpf.enabled != profile.hpf_enabled:

                state = (
                    "habilitado"
                    if profile.hpf_enabled
                    else "desabilitado"
                )

                self.add_warning(
                    title="High Pass Filter",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) deveria estar "
                        f"com o HPF {state}."
                    ),
                    recommendation=(
                        f"Ajuste o HPF para {state}."
                    ),
                    channel=channel.index,
                )

                continue

            #
            # Frequência
            #
            if (
                profile.hpf_enabled
                and profile.hpf_frequency is not None
                and abs(
                    channel.hpf.frequency -
                    profile.hpf_frequency
                ) > 0.1
            ):

                self.add_warning(
                    title="Frequência do HPF",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) está com o HPF em "
                        f"{channel.hpf.frequency:.1f} Hz."
                    ),
                    recommendation=(
                        f"Configure o HPF para "
                        f"{profile.hpf_frequency:.1f} Hz."
                    ),
                    channel=channel.index,
                )

        if (
            not self.result.has_errors
            and
            not self.result.has_warnings
        ):
            self.add_success(
                title="High Pass Filter",
                description=(
                    "Todos os canais estão com o "
                    "High Pass Filter configurado corretamente."
                ),
            )


