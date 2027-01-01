"""
==========================================================
Audio Copilot 

compressor_validator.py

Validador de Compressor.

Responsável por identificar configurações
inadequadas relacionadas ao compressor dos
canais da mesa de som.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from ai.models.channel_config import ChannelConfig
from ai.models.validation_issue import ValidationIssue
from ai.validators.base_validator import BaseValidator


class CompressorValidator(BaseValidator):
    """
    Validador do Compressor.

    Analisa a configuração do compressor
    procurando parâmetros que possam causar
    perda de dinâmica, bombeamento ou
    compressão excessiva.
    """

    # ======================================================
    # Limites recomendados
    # ======================================================

    RATIO_MAX = 6.0

    THRESHOLD_MIN = -40.0

    ATTACK_MAX = 50.0

    RELEASE_MIN = 50.0

    MAKEUP_GAIN_MAX = 12.0

    # ======================================================
    # Interface pública
    # ======================================================

    def validate(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:
        """
        Executa todas as validações do Compressor.
        """

        if not channel.enabled:
            return []

        if not channel.compressor.enabled:
            return []

        issues: list[ValidationIssue] = []

        issues.extend(
            self._check_ratio(channel)
        )

        issues.extend(
            self._check_threshold(channel)
        )

        issues.extend(
            self._check_attack(channel)
        )

        issues.extend(
            self._check_release(channel)
        )

        issues.extend(
            self._check_makeup_gain(channel)
        )

        return issues

    # ======================================================
    # Ratio
    # ======================================================

    def _check_ratio(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        ratio = channel.compressor.ratio

        if ratio <= self.RATIO_MAX:
            return []

        return [
            self.warning(
                channel=channel.display_name,
                parameter="Compressor Ratio",
                value=ratio,
                expected="≤ 6:1",
                problem="Ratio muito elevado.",
                explanation=(
                    "Compressões muito fortes reduzem a "
                    "dinâmica natural da voz ou instrumento."
                ),
                suggestion=(
                    "Utilize um Ratio entre 2:1 e 4:1 para "
                    "a maioria das aplicações."
                ),
            )
        ]

    # ======================================================
    # Threshold
    # ======================================================

    def _check_threshold(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        threshold = channel.compressor.threshold

        if threshold >= self.THRESHOLD_MIN:
            return []

        return [
            self.warning(
                channel=channel.display_name,
                parameter="Compressor Threshold",
                value=threshold,
                expected="≥ -40 dB",
                problem="Threshold muito baixo.",
                explanation=(
                    "O compressor permanecerá atuando quase "
                    "o tempo inteiro."
                ),
                suggestion=(
                    "Aumente o Threshold para que o compressor "
                    "atue apenas nos picos."
                ),
            )
        ]

    # ======================================================
    # Attack
    # ======================================================

    def _check_attack(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        attack = channel.compressor.attack

        if attack <= self.ATTACK_MAX:
            return []

        return [
            self.info(
                channel=channel.display_name,
                parameter="Compressor Attack",
                value=attack,
                expected="≤ 50 ms",
                problem="Attack muito lento.",
                explanation=(
                    "Ataques muito lentos podem permitir "
                    "picos excessivos antes da compressão."
                ),
                suggestion=(
                    "Reduza o Attack para melhorar o controle "
                    "dos transientes."
                ),
            )
        ]

    # ======================================================
    # Release
    # ======================================================

    def _check_release(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        release = channel.compressor.release

        if release >= self.RELEASE_MIN:
            return []

        return [
            self.warning(
                channel=channel.display_name,
                parameter="Compressor Release",
                value=release,
                expected="≥ 50 ms",
                problem="Release muito curto.",
                explanation=(
                    "O compressor poderá gerar efeito de "
                    "bombeamento (pumping)."
                ),
                suggestion=(
                    "Aumente o tempo de Release."
                ),
            )
        ]

    # ======================================================
    # Makeup Gain
    # ======================================================

    def _check_makeup_gain(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        makeup = channel.compressor.makeup_gain

        if makeup <= self.MAKEUP_GAIN_MAX:
            return []

        return [
            self.warning(
                channel=channel.display_name,
                parameter="Makeup Gain",
                value=makeup,
                expected="≤ 12 dB",
                problem="Makeup Gain excessivo.",
                explanation=(
                    "Ganhos elevados após a compressão podem "
                    "reintroduzir clipping e aumentar o risco "
                    "de microfonia."
                ),
                suggestion=(
                    "Utilize apenas o ganho necessário para "
                    "compensar a redução causada pelo compressor."
                ),
            )
        ]


