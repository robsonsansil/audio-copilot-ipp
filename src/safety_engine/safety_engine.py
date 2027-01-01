"""
safety_engine.py

Implementação principal do Safety Engine.

O Safety Engine é responsável por validar todas as ações produzidas pelo
Decision Engine antes de sua execução, garantindo que nenhuma ação
automática coloque a operação em risco.

Nesta primeira versão (I-108), o mecanismo realiza apenas a validação
mínima do nível de confiança definido na configuração. Novas regras de
segurança serão adicionadas em sprints futuras sem alterar a arquitetura
do módulo.

O módulo é totalmente independente de fabricantes de consoles.
"""

from __future__ import annotations

from src.decision_engine.decision import Decision

from .exceptions import InvalidSafetyConfigurationError
from .safety_configuration import SafetyConfiguration
from .safety_result import SafetyResult
from .safety_rule import SafetyRule


class SafetyEngine:
    """
    Motor responsável pela validação de segurança das decisões.
    """

    def __init__(
        self,
        configuration: SafetyConfiguration | None = None,
    ) -> None:
        self._configuration = (
            configuration
            if configuration is not None
            else SafetyConfiguration()
        )

    @property
    def configuration(self) -> SafetyConfiguration:
        """
        Retorna a configuração utilizada pelo Safety Engine.
        """
        return self._configuration

    def validate(
        self,
        decision: Decision,
    ) -> SafetyResult:
        """
        Valida uma decisão produzida pelo Decision Engine.
        """
        if self._configuration is None:
            raise InvalidSafetyConfigurationError(
                "Safety configuration is not defined."
            )

        if (
            decision.confidence
            < self._configuration.minimum_confidence
        ):
            return SafetyResult(
                allowed=False,
                rule=SafetyRule(
                    name="Minimum Confidence",
                ),
                message=(
                    "Decision confidence is below "
                    "the configured minimum."
                ),
            )

        return SafetyResult(
            allowed=True,
            rule=SafetyRule(
                name="Approved",
            ),
            message="Decision approved.",
        )

    def is_allowed(
        self,
        decision: Decision,
    ) -> bool:
        """
        Indica se uma decisão pode ser executada.
        """
        return self.validate(decision).allowed

