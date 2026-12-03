"""
Audio Copilot IPP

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
    Responsável por analisar a configuração
    de equalização de um canal.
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
        # Equalizador
        #

        equalizer = getattr(
            channel,
            "equalizer",
            None,
        )

        if equalizer is None:
            result.add_issue(
                EqualizationIssue(
                    title="Equalizador inexistente",
                    description=(
                        "O canal não possui configuração "
                        "de equalização."
                    ),
                    severity=(
                        EqualizationSeverity.WARNING
                    ),
                    recommendation=(
                        EqualizationRecommendation
                        .ENABLE_EQUALIZER
                    ),
                )
            )

            return result

        if not getattr(
            equalizer,
            "enabled",
            False,
        ):
            result.add_issue(
                EqualizationIssue(
                    title="Equalizador desabilitado",
                    description=(
                        "O equalizador está desabilitado."
                    ),
                    severity=(
                        EqualizationSeverity.WARNING
                    ),
                    recommendation=(
                        EqualizationRecommendation
                        .ENABLE_EQUALIZER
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
            result.add_issue(
                EqualizationIssue(
                    title="HPF inexistente",
                    description=(
                        "O equalizador não possui "
                        "configuração de HPF."
                    ),
                    severity=(
                        EqualizationSeverity.WARNING
                    ),
                    recommendation=(
                        EqualizationRecommendation
                        .ENABLE_HPF
                    ),
                )
            )

            return result

        if not getattr(
            hpf,
            "enabled",
            False,
        ):
            result.add_issue(
                EqualizationIssue(
                    title="HPF desabilitado",
                    description=(
                        "O filtro passa-altas está "
                        "desabilitado."
                    ),
                    severity=(
                        EqualizationSeverity.WARNING
                    ),
                    recommendation=(
                        EqualizationRecommendation
                        .ENABLE_HPF
                    ),
                )
            )

        #
        # LPF
        #

        lpf = getattr(
            equalizer,
            "lpf",
            None,
        )

        if lpf is None:
            result.add_issue(
                EqualizationIssue(
                    title="LPF inexistente",
                    description=(
                        "O equalizador não possui "
                        "configuração de LPF."
                    ),
                    severity=(
                        EqualizationSeverity.WARNING
                    ),
                    recommendation=(
                        EqualizationRecommendation
                        .ENABLE_LPF
                    ),
                )
            )

            return result

        if not getattr(
            lpf,
            "enabled",
            False,
        ):
            result.add_issue(
                EqualizationIssue(
                    title="LPF desabilitado",
                    description=(
                        "O filtro passa-baixas está "
                        "desabilitado."
                    ),
                    severity=(
                        EqualizationSeverity.WARNING
                    ),
                    recommendation=(
                        EqualizationRecommendation
                        .ENABLE_LPF
                    ),
                )
            )

        return result