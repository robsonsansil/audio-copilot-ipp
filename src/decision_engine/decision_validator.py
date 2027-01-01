"""
decision_validator.py

Validador do Decision Engine.

Este módulo concentra as regras de validação das entidades produzidas
pelo Decision Engine. Seu objetivo é garantir que apenas decisões
consistentes sejam entregues às camadas posteriores da plataforma.

O validador é independente de fabricantes e não executa nenhuma ação;
ele apenas verifica a integridade dos objetos.
"""

from __future__ import annotations

from .action import Action
from .decision import Decision
from .decision_configuration import DecisionConfiguration
from .decision_result import DecisionResult
from .exceptions import (
    InvalidActionPlanError,
    InvalidConfidenceError,
    InvalidDecisionError,
)


class DecisionValidator:
    """
    Responsável por validar objetos produzidos pelo Decision Engine.
    """

    def __init__(
        self,
        configuration: DecisionConfiguration | None = None,
    ) -> None:
        self._configuration = (
            configuration
            if configuration is not None
            else DecisionConfiguration()
        )

    @property
    def configuration(self) -> DecisionConfiguration:
        """
        Configuração utilizada pelo validador.
        """
        return self._configuration

    def validate(self, decision: Decision) -> None:
        """
        Valida uma Decision.

        Raises
        ------
        InvalidDecisionError
            Quando a decisão é inconsistente.
        """

        if decision is None:
            raise InvalidDecisionError("Decision cannot be None.")

        if not (
            0.0 <= decision.confidence <= 1.0
        ):
            raise InvalidConfidenceError(
                "Confidence must be between 0.0 and 1.0."
            )

        if (
            decision.action_plan.action
            is Action.NONE
        ):
            raise InvalidActionPlanError(
                "ActionPlan must contain a valid action."
            )

        if (
            len(decision.action_plan.parameters)
            > self.configuration.maximum_action_parameters
        ):
            raise InvalidActionPlanError(
                "ActionPlan contains too many parameters."
            )

        if (
            not self.configuration.allow_empty_reason
            and not decision.action_plan.reason.title.strip()
        ):
            raise InvalidActionPlanError(
                "DecisionReason cannot be empty."
            )

    def validate_result(
        self,
        result: DecisionResult,
    ) -> None:
        """
        Valida um DecisionResult.
        """

        self.validate(result.decision)

    def is_valid(
        self,
        decision: Decision,
    ) -> bool:
        """
        Retorna True quando a Decision é válida.
        """

        try:
            self.validate(decision)
            return True
        except Exception:
            return False

    def is_result_valid(
        self,
        result: DecisionResult,
    ) -> bool:
        """
        Retorna True quando o DecisionResult é válido.
        """

        try:
            self.validate_result(result)
            return True
        except Exception:
            return False

