"""
Audio Copilot 
EQ Rules

Verifica se o Equalizador (EQ) dos canais está de acordo
com o perfil de recomendação.
"""

from __future__ import annotations

from audio.eq import EqualizerBand
from checklist.rules.mixer_rule import MixerRule
from recommendations.registry import RecommendationRegistry


class EqRule(MixerRule):
    """
    Valida o Equalizador (EQ) dos canais.
    """

    @property
    def name(self) -> str:
        return "Equalizer"

    def validate(self) -> None:
        """
        Executa a validação do Equalizador.
        """

        for channel in self.channels:

            profile = RecommendationRegistry.get(channel.type)

            if channel.eq.enabled != profile.eq_enabled:

                state = (
                    "habilitado"
                    if profile.eq_enabled
                    else "desabilitado"
                )

                self.add_warning(
                    title="Equalizador",
                    description=(
                        f"O canal {channel.index:02d} "
                        f"({channel.name}) deveria estar "
                        f"com o EQ {state}."
                    ),
                    recommendation=(
                        f"Ajuste o Equalizador para {state}."
                    ),
                    channel=channel.index,
                )

                continue

            self._validate_band(
                channel,
                "LOW",
                channel.eq.low,
                profile.eq.low,
            )

            self._validate_band(
                channel,
                "LOW MID",
                channel.eq.low_mid,
                profile.eq.low_mid,
            )

            self._validate_band(
                channel,
                "HIGH MID",
                channel.eq.high_mid,
                profile.eq.high_mid,
            )

            self._validate_band(
                channel,
                "HIGH",
                channel.eq.high,
                profile.eq.high,
            )

        if (
            not self.result.has_errors
            and
            not self.result.has_warnings
        ):
            self.add_success(
                title="Equalizador",
                description=(
                    "Todos os canais estão com o "
                    "Equalizador configurado corretamente."
                ),
            )

    def _validate_band(
        self,
        channel,
        band_name: str,
        current: EqualizerBand,
        expected: EqualizerBand,
    ) -> None:
        """
        Valida uma banda do equalizador.
        """

        if current.enabled != expected.enabled:

            self.add_warning(
                title=f"EQ - {band_name}",
                description=(
                    f"O canal {channel.index:02d} "
                    f"({channel.name}) possui a banda "
                    f"{band_name} com estado incorreto."
                ),
                recommendation=(
                    f"Revise a configuração da banda "
                    f"{band_name}."
                ),
                channel=channel.index,
            )

            return

        if abs(current.frequency - expected.frequency) > 0.1:

            self.add_warning(
                title=f"EQ - {band_name}",
                description=(
                    f"O canal {channel.index:02d} "
                    f"({channel.name}) possui frequência "
                    f"diferente da recomendada."
                ),
                recommendation=(
                    f"Configure para "
                    f"{expected.frequency:.1f} Hz."
                ),
                channel=channel.index,
            )

        if abs(current.gain - expected.gain) > 0.1:

            self.add_warning(
                title=f"EQ - {band_name}",
                description=(
                    f"O canal {channel.index:02d} "
                    f"({channel.name}) possui ganho "
                    f"diferente da recomendação."
                ),
                recommendation=(
                    f"Configure para "
                    f"{expected.gain:.1f} dB."
                ),
                channel=channel.index,
            )

        if abs(current.q - expected.q) > 0.01:

            self.add_warning(
                title=f"EQ - {band_name}",
                description=(
                    f"O canal {channel.index:02d} "
                    f"({channel.name}) possui fator Q "
                    f"diferente da recomendação."
                ),
                recommendation=(
                    f"Configure para "
                    f"{expected.q:.2f}."
                ),
                channel=channel.index,
            )


