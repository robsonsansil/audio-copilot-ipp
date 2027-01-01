"""
Audio Copilot 
Aux Send Rule

Verifica se os envios AUX dos canais estão de acordo
com o perfil de recomendação.
"""

from __future__ import annotations

from checklist.rules.mixer_rule import MixerRule
from recommendations.registry import RecommendationRegistry


class AuxSendRule(MixerRule):
    """
    Valida os envios AUX dos canais.
    """

    @property
    def name(self) -> str:
        return "Aux Send"

    def validate(self) -> None:
        """
        Executa a validação dos envios AUX.
        """

        for channel in self.channels:

            profile = RecommendationRegistry.get(channel.type)

            for expected in profile.aux_sends:

                current = next(
                    (
                        aux
                        for aux in channel.aux_sends
                        if aux.bus == expected.bus
                    ),
                    None,
                )

                # --------------------------------------------------
                # AUX inexistente
                # --------------------------------------------------

                if current is None:

                    self.add_warning(
                        title="Envio AUX inexistente",
                        description=(
                            f"O canal {channel.index:02d} "
                            f"({channel.name}) não possui "
                            f"configuração para AUX {expected.bus}."
                        ),
                        recommendation=(
                            f"Configure o envio para "
                            f"AUX {expected.bus}."
                        ),
                        channel=channel.index,
                    )

                    continue

                # --------------------------------------------------
                # Habilitado
                # --------------------------------------------------

                if current.enabled != expected.enabled:

                    state = (
                        "habilitado"
                        if expected.enabled
                        else "desabilitado"
                    )

                    self.add_warning(
                        title=f"AUX {expected.bus}",
                        description=(
                            f"O envio AUX {expected.bus} "
                            f"está configurado incorretamente."
                        ),
                        recommendation=(
                            f"Configure o AUX {expected.bus} "
                            f"como {state}."
                        ),
                        channel=channel.index,
                    )

                # --------------------------------------------------
                # Mute
                # --------------------------------------------------

                if current.muted != expected.muted:

                    state = (
                        "mutado"
                        if expected.muted
                        else "desmutado"
                    )

                    self.add_warning(
                        title=f"AUX {expected.bus}",
                        description=(
                            f"O estado de mute do AUX "
                            f"{expected.bus} está incorreto."
                        ),
                        recommendation=(
                            f"Deixe o AUX {expected.bus} "
                            f"{state}."
                        ),
                        channel=channel.index,
                    )

                # --------------------------------------------------
                # Pre/Post Fader
                # --------------------------------------------------

                if current.pre_fader != expected.pre_fader:

                    mode = (
                        "Pre Fader"
                        if expected.pre_fader
                        else "Post Fader"
                    )

                    self.add_warning(
                        title=f"AUX {expected.bus}",
                        description=(
                            f"O modo do AUX "
                            f"{expected.bus} está incorreto."
                        ),
                        recommendation=(
                            f"Configure como {mode}."
                        ),
                        channel=channel.index,
                    )

                # --------------------------------------------------
                # Nível
                # --------------------------------------------------

                if abs(current.level - expected.level) > 0.5:

                    self.add_warning(
                        title=f"AUX {expected.bus}",
                        description=(
                            f"O nível do AUX "
                            f"{expected.bus} difere "
                            f"do recomendado."
                        ),
                        recommendation=(
                            f"Ajuste para "
                            f"{expected.level:.1f} dB."
                        ),
                        channel=channel.index,
                    )

        if (
            not self.result.has_errors
            and not self.result.has_warnings
        ):
            self.add_success(
                title="Aux Send",
                description=(
                    "Todos os envios AUX estão "
                    "configurados corretamente."
                ),
            )


