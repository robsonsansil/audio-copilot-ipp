"""
==========================================================
Audio Copilot 

gain_validator.py

Validador de Gain.

Responsável por identificar configurações
inadequadas relacionadas ao ganho (pré-amplificador)
dos canais da mesa de som.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from ai.models.channel_config import ChannelConfig
from ai.models.validation_issue import ValidationIssue
from ai.validators.base_validator import BaseValidator


class GainValidator(BaseValidator):
    """
    Validador de Gain.

    Analisa o pré-amplificador do canal,
    verificando clipping, headroom,
    ganho e nível de sinal.
    """

    # ======================================================
    # Limites recomendados
    # ======================================================

    MIN_GAIN = -10.0
    MAX_GAIN = 40.0

    IDEAL_PEAK_MIN = -12.0
    IDEAL_PEAK_MAX = -6.0

    CLIPPING_LEVEL = 0.0

    LOW_SIGNAL = -60.0

    MIN_HEADROOM = 6.0

    # ======================================================
    # Interface pública
    # ======================================================

    def validate(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:
        """
        Executa todas as validações de Gain.

        Parameters
        ----------
        channel:
            Canal a ser analisado.

        Returns
        -------
        list[ValidationIssue]
        """

        issues: list[ValidationIssue] = []

        if not channel.enabled:
            return issues

        issues.extend(self._check_clipping(channel))
        issues.extend(self._check_headroom(channel))
        issues.extend(self._check_gain(channel))
        issues.extend(self._check_signal(channel))
        issues.extend(self._check_gain_vs_peak(channel))

        return issues

    # ======================================================
    # Clipping
    # ======================================================

    def _check_clipping(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        if not channel.is_clipping:
            return []

        return [
            self.critical(
                channel=channel.display_name,
                parameter="Peak",
                value=channel.peak,
                expected="< 0 dBFS",
                problem="Canal clipando.",
                explanation=(
                    "O sinal atingiu ou ultrapassou 0 dBFS, "
                    "causando distorção digital."
                ),
                suggestion=(
                    "Reduza imediatamente o ganho do "
                    "pré-amplificador."
                ),
            )
        ]

    # ======================================================
    # Headroom
    # ======================================================

    def _check_headroom(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        if not channel.has_signal:
            return []

        if channel.headroom >= self.MIN_HEADROOM:
            return []

        return [
            self.warning(
                channel=channel.display_name,
                parameter="Headroom",
                value=channel.headroom,
                expected=f">= {self.MIN_HEADROOM:.1f} dB",
                problem="Headroom insuficiente.",
                explanation=(
                    "Existe pouca margem antes do clipping."
                ),
                suggestion=(
                    "Reduza levemente o ganho para manter "
                    "uma margem de segurança."
                ),
            )
        ]

    # ======================================================
    # Gain
    # ======================================================

    def _check_gain(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        issues: list[ValidationIssue] = []

        if channel.gain < self.MIN_GAIN:

            issues.append(
                self.warning(
                    channel=channel.display_name,
                    parameter="Gain",
                    value=channel.gain,
                    expected=f"{self.MIN_GAIN:.0f} dB até {self.MAX_GAIN:.0f} dB",
                    problem="Gain muito baixo.",
                    explanation=(
                        "O pré-amplificador pode não estar "
                        "aproveitando toda sua faixa dinâmica."
                    ),
                    suggestion=(
                        "Aumente o ganho durante a passagem "
                        "de som."
                    ),
                )
            )

        elif channel.gain > self.MAX_GAIN:

            issues.append(
                self.warning(
                    channel=channel.display_name,
                    parameter="Gain",
                    value=channel.gain,
                    expected=f"{self.MIN_GAIN:.0f} dB até {self.MAX_GAIN:.0f} dB",
                    problem="Gain muito alto.",
                    explanation=(
                        "Ganhos elevados aumentam o risco "
                        "de clipping e microfonia."
                    ),
                    suggestion=(
                        "Reduza o ganho até atingir um "
                        "nível seguro."
                    ),
                )
            )

        return issues

    # ======================================================
    # Nível de sinal
    # ======================================================

    def _check_signal(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        if not channel.has_signal:

            return [
                self.info(
                    channel=channel.display_name,
                    parameter="Peak",
                    value=channel.peak,
                    expected="Sinal presente",
                    problem="Canal sem sinal.",
                    explanation=(
                        "Nenhum sinal foi detectado."
                    ),
                    suggestion=(
                        "Verifique microfone, cabo, "
                        "instrumento ou fonte de áudio."
                    ),
                )
            ]

        if channel.peak <= self.LOW_SIGNAL:

            return [
                self.info(
                    channel=channel.display_name,
                    parameter="Peak",
                    value=channel.peak,
                    expected="Maior que -60 dBFS",
                    problem="Sinal muito fraco.",
                    explanation=(
                        "O nível recebido pelo "
                        "pré-amplificador é muito baixo."
                    ),
                    suggestion=(
                        "Verifique a captação antes de "
                        "aumentar o ganho."
                    ),
                )
            ]

        return []

    # ======================================================
    # Correlação Gain x Peak
    # ======================================================

    def _check_gain_vs_peak(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        if not channel.has_signal:
            return []

        if (
            channel.gain > 30
            and channel.peak < -30
        ):

            return [
                self.warning(
                    channel=channel.display_name,
                    parameter="Gain",
                    value=channel.gain,
                    expected="Compatível com o nível do sinal",
                    problem="Ganho elevado para um sinal muito baixo.",
                    explanation=(
                        "Mesmo com muito ganho o sinal "
                        "continua fraco."
                    ),
                    suggestion=(
                        "Verifique microfone, cabo, DI "
                        "ou instrumento antes de aumentar "
                        "ainda mais o ganho."
                    ),
                )
            ]

        return []


