"""
Audio Copilot 
Gate Rule

Verifica se o Gate dos canais está de acordo
com o perfil de recomendação.
"""

from __future__ import annotations

from checklist.rules.mixer_rule import MixerRule
from recommendations.registry import RecommendationRegistry


class GateRule(MixerRule):
    """
    Valida o Gate dos canais.
    """

    @property
    def name(self) -> str:
        return "Gate"

    def validate(self) -> None:
        """
        Executa a validação do Gate.
        """

        for channel in self.channels:

            profile = RecommendationRegistry.get(channel.type)

            #
            # Gate habilitado
            #
            if channel.gate.enabled != profile.gate_enabled:

                state = (
                    "habilitado"
                    if profile.gate_enabled
                    else "desabilitado"
                )

                self.add_warning(
                    title="Gate",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) deveria estar "
                        f"com o Gate {state}."
                    ),
                    recommendation=(
                        f"Ajuste o Gate para {state}."
                    ),
                    channel=channel.index,
                )

                continue

            #
            # Os parâmetros abaixo só são verificados
            # quando o Gate deve estar habilitado.
            #
            if not profile.gate_enabled:
                continue

            #
            # Threshold
            #
            if (
                hasattr(profile, "gate_threshold")
                and profile.gate_threshold is not None
                and abs(
                    channel.gate.threshold -
                    profile.gate_threshold
                ) > 0.1
            ):

                self.add_warning(
                    title="Threshold do Gate",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) possui Threshold "
                        f"diferente do recomendado."
                    ),
                    recommendation=(
                        f"Configure o Threshold para "
                        f"{profile.gate_threshold:.1f} dB."
                    ),
                    channel=channel.index,
                )

            #
            # Attack
            #
            if (
                hasattr(profile, "gate_attack")
                and profile.gate_attack is not None
                and abs(
                    channel.gate.attack -
                    profile.gate_attack
                ) > 0.1
            ):

                self.add_warning(
                    title="Attack do Gate",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) possui Attack "
                        f"diferente do recomendado."
                    ),
                    recommendation=(
                        f"Configure o Attack para "
                        f"{profile.gate_attack:.1f} ms."
                    ),
                    channel=channel.index,
                )

            #
            # Hold
            #
            if (
                hasattr(profile, "gate_hold")
                and profile.gate_hold is not None
                and abs(
                    channel.gate.hold -
                    profile.gate_hold
                ) > 0.1
            ):

                self.add_warning(
                    title="Hold do Gate",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) possui Hold "
                        f"diferente do recomendado."
                    ),
                    recommendation=(
                        f"Configure o Hold para "
                        f"{profile.gate_hold:.1f} ms."
                    ),
                    channel=channel.index,
                )

            #
            # Release
            #
            if (
                hasattr(profile, "gate_release")
                and profile.gate_release is not None
                and abs(
                    channel.gate.release -
                    profile.gate_release
                ) > 0.1
            ):

                self.add_warning(
                    title="Release do Gate",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) possui Release "
                        f"diferente do recomendado."
                    ),
                    recommendation=(
                        f"Configure o Release para "
                        f"{profile.gate_release:.1f} ms."
                    ),
                    channel=channel.index,
                )

        if (
            not self.result.has_errors
            and
            not self.result.has_warnings
        ):
            self.add_success(
                title="Gate",
                description=(
                    "Todos os canais estão com o "
                    "Gate configurado corretamente."
                ),
            )


