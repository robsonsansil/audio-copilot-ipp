"""
==========================================================
Audio Copilot 

gate_validator.py

Validador de Gate.

Responsável por identificar configurações
inadequadas relacionadas ao Noise Gate.

No ambiente da Igreja Presbiteriana de Piracicaba,
o uso de Gate normalmente não é recomendado, pois
a equipe trabalha priorizando boa regulagem de ganho,
compressão e equalização.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from ai.models.channel_config import ChannelConfig
from ai.models.validation_issue import ValidationIssue
from ai.validators.base_validator import BaseValidator


class GateValidator(BaseValidator):
    """
    Validador do Noise Gate.

    Analisa a configuração do Gate do canal
    e identifica situações que possam causar
    perda de naturalidade ou cortes no áudio.
    """

    # ======================================================
    # Configuração recomendada
    # ======================================================

    GATE_RECOMMENDED = False

    THRESHOLD_MAX = -20.0

    ATTACK_MAX = 20.0

    HOLD_MIN = 20.0

    RELEASE_MIN = 50.0

    DEPTH_MAX = -80.0

    # ======================================================
    # Interface pública
    # ======================================================

    def validate(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:
        """
        Executa todas as validações do Gate.
        """

        if not channel.enabled:
            return []

        issues: list[ValidationIssue] = []

        issues.extend(
            self._check_gate_enabled(channel)
        )

        if not channel.gate.enabled:
            return issues

        issues.extend(
            self._check_threshold(channel)
        )

        issues.extend(
            self._check_attack(channel)
        )

        issues.extend(
            self._check_hold(channel)
        )

        issues.extend(
            self._check_release(channel)
        )

        issues.extend(
            self._check_depth(channel)
        )

        return issues

    # ======================================================
    # Uso do Gate
    # ======================================================

    def _check_gate_enabled(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        if not channel.gate.enabled:
            return []

        return [
            self.info(
                channel=channel.display_name,
                parameter="Gate",
                value="Ligado",
                expected="Desligado",
                problem="Gate habilitado.",
                explanation=(
                    "No padrão de operação adotado pelo "
                    "Audio Copilot  o Gate normalmente "
                    "não é utilizado."
                ),
                suggestion=(
                    "Utilize Gate apenas quando houver "
                    "uma necessidade técnica claramente "
                    "identificada."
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

        threshold = channel.gate.threshold

        if threshold <= self.THRESHOLD_MAX:
            return []

        return [
            self.warning(
                channel=channel.display_name,
                parameter="Gate Threshold",
                value=threshold,
                expected="≤ -20 dB",
                problem="Threshold muito alto.",
                explanation=(
                    "O Gate poderá cortar o início das "
                    "palavras ou notas do instrumento."
                ),
                suggestion=(
                    "Reduza o Threshold até que o Gate "
                    "abra naturalmente."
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

        attack = channel.gate.attack

        if attack <= self.ATTACK_MAX:
            return []

        return [
            self.warning(
                channel=channel.display_name,
                parameter="Gate Attack",
                value=attack,
                expected="≤ 20 ms",
                problem="Attack muito lento.",
                explanation=(
                    "Ataques lentos podem remover o início "
                    "das palavras ou das notas."
                ),
                suggestion=(
                    "Utilize um Attack mais rápido."
                ),
            )
        ]

    # ======================================================
    # Hold
    # ======================================================

    def _check_hold(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        hold = channel.gate.hold

        if hold >= self.HOLD_MIN:
            return []

        return [
            self.info(
                channel=channel.display_name,
                parameter="Gate Hold",
                value=hold,
                expected="≥ 20 ms",
                problem="Hold muito curto.",
                explanation=(
                    "O Gate poderá abrir e fechar de forma "
                    "muito rápida."
                ),
                suggestion=(
                    "Aumente o Hold para uma transição "
                    "mais natural."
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

        release = channel.gate.release

        if release >= self.RELEASE_MIN:
            return []

        return [
            self.warning(
                channel=channel.display_name,
                parameter="Gate Release",
                value=release,
                expected="≥ 50 ms",
                problem="Release muito curto.",
                explanation=(
                    "O fechamento do Gate poderá ocorrer "
                    "de forma perceptível."
                ),
                suggestion=(
                    "Aumente o tempo de Release."
                ),
            )
        ]

    # ======================================================
    # Depth
    # ======================================================

    def _check_depth(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        depth = channel.gate.depth

        if depth > self.DEPTH_MAX:
            return []

        return [
            self.info(
                channel=channel.display_name,
                parameter="Gate Depth",
                value=depth,
                expected=">-80 dB",
                problem="Depth muito elevada.",
                explanation=(
                    "Uma atenuação muito grande pode tornar "
                    "o fechamento do Gate artificial."
                ),
                suggestion=(
                    "Utilize uma Depth mais moderada."
                ),
            )
        ]


