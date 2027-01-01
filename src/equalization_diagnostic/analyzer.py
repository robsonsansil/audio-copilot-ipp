"""
Audio Copilot 

Analisador do diagnóstico de equalização.
"""

from equalization_diagnostic.issue import (
    EqualizationIssue,
)
from equalization_diagnostic.recommendation import (
    EqualizationRecommendation,
)
from equalization_diagnostic.result import (
    EqualizationResult,
)
from equalization_diagnostic.severity import (
    EqualizationSeverity,
)


class EqualizationAnalyzer:
    """
    Analisa a configuração de equalização
    de um canal.
    """

    def analyze(
        self,
        channel,
    ) -> EqualizationResult:
        """
        Executa o diagnóstico de equalização.
        """

        result = EqualizationResult()

        #
        # Estado inicial da conformidade.
        #

        result.gain_ok = True
        result.frequency_ok = True
        result.q_ok = True
        result.hpf_ok = True
        result.lpf_ok = True

        equalizer = getattr(
            channel,
            "equalizer",
            None,
        )

        #
        # Equalizador inexistente
        #
        if equalizer is None:

            result.gain_ok = False
            result.frequency_ok = False
            result.q_ok = False
            result.hpf_ok = False
            result.lpf_ok = False

            result.add_issue(
                EqualizationIssue(
                    title="Equalizador inexistente",
                    description=(
                        "O canal não possui "
                        "configuração de equalização."
                    ),
                    severity=EqualizationSeverity.WARNING,
                    recommendation=(
                        EqualizationRecommendation.ENABLE_EQUALIZER
                    ),
                )
            )
            return result

        #
        # Equalizador desabilitado
        #
        if not equalizer.enabled:

            result.gain_ok = False
            result.frequency_ok = False
            result.q_ok = False
            result.hpf_ok = False
            result.lpf_ok = False

            result.add_issue(
                EqualizationIssue(
                    title="Equalizador desabilitado",
                    description=(
                        "O equalizador está "
                        "desabilitado."
                    ),
                    severity=EqualizationSeverity.WARNING,
                    recommendation=(
                        EqualizationRecommendation.ENABLE_EQUALIZER
                    ),
                )
            )
            return result

        #
        # HPF
        #
        hpf = getattr(
            equalizer,
            "hpf",
            None,
        )

        if hpf is None:

            result.hpf_ok = False

            result.add_issue(
                EqualizationIssue(
                    title="HPF inexistente",
                    description=(
                        "O filtro passa-altas "
                        "não foi encontrado."
                    ),
                    severity=EqualizationSeverity.WARNING,
                    recommendation=(
                        EqualizationRecommendation.ENABLE_HPF
                    ),
                )
            )
            return result

        if not hpf.enabled:

            result.hpf_ok = False

            result.add_issue(
                EqualizationIssue(
                    title="HPF desabilitado",
                    description=(
                        "O filtro passa-altas "
                        "está desabilitado."
                    ),
                    severity=EqualizationSeverity.WARNING,
                    recommendation=(
                        EqualizationRecommendation.ENABLE_HPF
                    ),
                )
            )
            return result

        #
        # LPF
        #
        lpf = getattr(
            equalizer,
            "lpf",
            None,
        )

        if lpf is None:

            result.lpf_ok = False

            result.add_issue(
                EqualizationIssue(
                    title="LPF inexistente",
                    description=(
                        "O filtro passa-baixas "
                        "não foi encontrado."
                    ),
                    severity=EqualizationSeverity.WARNING,
                    recommendation=(
                        EqualizationRecommendation.ENABLE_LPF
                    ),
                )
            )
            return result

        if not lpf.enabled:

            result.lpf_ok = False

            result.add_issue(
                EqualizationIssue(
                    title="LPF desabilitado",
                    description=(
                        "O filtro passa-baixas "
                        "está desabilitado."
                    ),
                    severity=EqualizationSeverity.WARNING,
                    recommendation=(
                        EqualizationRecommendation.ENABLE_LPF
                    ),
                )
            )
            return result

        #
        # Banda Low
        #
        low = getattr(
            equalizer,
            "low",
            None,
        )

        if low is None:

            result.gain_ok = False

            result.add_issue(
                EqualizationIssue(
                    title="Banda Low inexistente",
                    description=(
                        "A banda Low "
                        "não foi encontrada."
                    ),
                    severity=EqualizationSeverity.WARNING,
                    recommendation=(
                        EqualizationRecommendation.REVIEW_EQUALIZATION
                    ),
                )
            )
            return result

        if not low.enabled:

            result.gain_ok = False

            result.add_issue(
                EqualizationIssue(
                    title="Banda Low desabilitada",
                    description=(
                        "A banda Low "
                        "está desabilitada."
                    ),
                    severity=EqualizationSeverity.WARNING,
                    recommendation=(
                        EqualizationRecommendation.REVIEW_EQUALIZATION
                    ),
                )
            )
            return result

        #
        # Banda Low Mid
        #
        low_mid = getattr(
            equalizer,
            "low_mid",
            None,
        )

        if low_mid is None:

            result.gain_ok = False

            result.add_issue(
                EqualizationIssue(
                    title="Banda Low Mid inexistente",
                    description=(
                        "A banda Low Mid "
                        "não foi encontrada."
                    ),
                    severity=EqualizationSeverity.WARNING,
                    recommendation=(
                        EqualizationRecommendation.REVIEW_EQUALIZATION
                    ),
                )
            )
            return result

        if not low_mid.enabled:

            result.gain_ok = False

            result.add_issue(
                EqualizationIssue(
                    title="Banda Low Mid desabilitada",
                    description=(
                        "A banda Low Mid "
                        "está desabilitada."
                    ),
                    severity=EqualizationSeverity.WARNING,
                    recommendation=(
                        EqualizationRecommendation.REVIEW_EQUALIZATION
                    ),
                )
            )
            return result

        #
        # Banda High Mid
        #
        high_mid = getattr(
            equalizer,
            "high_mid",
            None,
        )

        if high_mid is None:

            result.gain_ok = False

            result.add_issue(
                EqualizationIssue(
                    title="Banda High Mid inexistente",
                    description=(
                        "A banda High Mid "
                        "não foi encontrada."
                    ),
                    severity=EqualizationSeverity.WARNING,
                    recommendation=(
                        EqualizationRecommendation.REVIEW_EQUALIZATION
                    ),
                )
            )
            return result

        if not high_mid.enabled:

            result.gain_ok = False

            result.add_issue(
                EqualizationIssue(
                    title="Banda High Mid desabilitada",
                    description=(
                        "A banda High Mid "
                        "está desabilitada."
                    ),
                    severity=EqualizationSeverity.WARNING,
                    recommendation=(
                        EqualizationRecommendation.REVIEW_EQUALIZATION
                    ),
                )
            )
            return result

        #
        # Banda High
        #
        high = getattr(
            equalizer,
            "high",
            None,
        )

        if high is None:

            result.gain_ok = False

            result.add_issue(
                EqualizationIssue(
                    title="Banda High inexistente",
                    description=(
                        "A banda High "
                        "não foi encontrada."
                    ),
                    severity=EqualizationSeverity.WARNING,
                    recommendation=(
                        EqualizationRecommendation.REVIEW_EQUALIZATION
                    ),
                )
            )
            return result

        if not high.enabled:

            result.gain_ok = False

            result.add_issue(
                EqualizationIssue(
                    title="Banda High desabilitada",
                    description=(
                        "A banda High "
                        "está desabilitada."
                    ),
                    severity=EqualizationSeverity.WARNING,
                    recommendation=(
                        EqualizationRecommendation.REVIEW_EQUALIZATION
                    ),
                )
            )
            return result

        return result

