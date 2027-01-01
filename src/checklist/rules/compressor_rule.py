"""
Audio Copilot 
Compressor Rule

Verifica se o Compressor dos canais está de acordo
com o perfil de recomendação.
"""

from __future__ import annotations

from checklist.rules.mixer_rule import MixerRule
from recommendations.registry import RecommendationRegistry


class CompressorRule(MixerRule):
    """
    Valida o Compressor dos canais.
    """

    @property
    def name(self) -> str:
        return "Compressor"

    def validate(self) -> None:
        """
        Executa a validação do Compressor.
        """

        for channel in self.channels:

            profile = RecommendationRegistry.get(channel.type)

            #
            # Compressor habilitado
            #
            if (
                channel.compressor.enabled
                != profile.compressor_enabled
            ):

                state = (
                    "habilitado"
                    if profile.compressor_enabled
                    else "desabilitado"
                )

                self.add_warning(
                    title="Compressor",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) deveria estar "
                        f"com o Compressor {state}."
                    ),
                    recommendation=(
                        f"Ajuste o Compressor para {state}."
                    ),
                    channel=channel.index,
                )

                continue

            #
            # Os parâmetros abaixo só são verificados
            # quando o Compressor deve estar habilitado.
            #
            if not profile.compressor_enabled:
                continue

            #
            # Threshold
            #
            if (
                hasattr(profile, "compressor_threshold")
                and profile.compressor_threshold is not None
                and abs(
                    channel.compressor.threshold
                    - profile.compressor_threshold
                ) > 0.1
            ):

                self.add_warning(
                    title="Threshold do Compressor",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) possui Threshold "
                        f"diferente do recomendado."
                    ),
                    recommendation=(
                        f"Configure o Threshold para "
                        f"{profile.compressor_threshold:.1f} dB."
                    ),
                    channel=channel.index,
                )

            #
            # Ratio
            #
            if (
                hasattr(profile, "compressor_ratio")
                and profile.compressor_ratio is not None
                and abs(
                    channel.compressor.ratio
                    - profile.compressor_ratio
                ) > 0.01
            ):

                self.add_warning(
                    title="Ratio do Compressor",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) possui Ratio "
                        f"diferente do recomendado."
                    ),
                    recommendation=(
                        f"Configure o Ratio para "
                        f"{profile.compressor_ratio:.2f}:1."
                    ),
                    channel=channel.index,
                )

            #
            # Attack
            #
            if (
                hasattr(profile, "compressor_attack")
                and profile.compressor_attack is not None
                and abs(
                    channel.compressor.attack
                    - profile.compressor_attack
                ) > 0.1
            ):

                self.add_warning(
                    title="Attack do Compressor",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) possui Attack "
                        f"diferente do recomendado."
                    ),
                    recommendation=(
                        f"Configure o Attack para "
                        f"{profile.compressor_attack:.1f} ms."
                    ),
                    channel=channel.index,
                )

            #
            # Release
            #
            if (
                hasattr(profile, "compressor_release")
                and profile.compressor_release is not None
                and abs(
                    channel.compressor.release
                    - profile.compressor_release
                ) > 0.1
            ):

                self.add_warning(
                    title="Release do Compressor",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) possui Release "
                        f"diferente do recomendado."
                    ),
                    recommendation=(
                        f"Configure o Release para "
                        f"{profile.compressor_release:.1f} ms."
                    ),
                    channel=channel.index,
                )

            #
            # Makeup Gain
            #
            if (
                hasattr(profile, "compressor_makeup_gain")
                and profile.compressor_makeup_gain is not None
                and abs(
                    channel.compressor.makeup_gain
                    - profile.compressor_makeup_gain
                ) > 0.1
            ):

                self.add_warning(
                    title="Makeup Gain do Compressor",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) possui Makeup Gain "
                        f"diferente do recomendado."
                    ),
                    recommendation=(
                        f"Configure o Makeup Gain para "
                        f"{profile.compressor_makeup_gain:.1f} dB."
                    ),
                    channel=channel.index,
                )

        if (
            not self.result.has_errors
            and
            not self.result.has_warnings
        ):
            self.add_success(
                title="Compressor",
                description=(
                    "Todos os canais estão com o "
                    "Compressor configurado corretamente."
                ),
            )


