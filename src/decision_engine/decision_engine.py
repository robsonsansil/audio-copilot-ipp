"""
decision_engine.py

Implementação principal do Decision Engine.

O Decision Engine é responsável por produzir uma Decision a partir das
informações recebidas da camada de conhecimento (Knowledge Engine).

Nesta sprint (I-106), o motor possui uma implementação base, cuja
responsabilidade é apenas encapsular os componentes necessários para a
tomada de decisão. Algoritmos mais sofisticados serão adicionados em
sprints futuras.

O módulo é totalmente independente de fabricantes de consoles.
"""

from __future__ import annotations

from .action import Action
from .action_plan import ActionPlan
from .decision import Decision
from .decision_configuration import DecisionConfiguration
from .decision_reason import DecisionReason
from .decision_result import DecisionResult
from .decision_status import DecisionStatus
from .decision_validator import DecisionValidator
from .priority import Priority


class DecisionEngine:
    """
    Motor responsável pela geração de decisões.
    """

    def __init__(
        self,
        configuration: DecisionConfiguration | None = None,
        validator: DecisionValidator | None = None,
        knowledge_provider: object | None = None,
    ) -> None:
        self._configuration = (
            configuration
            if configuration is not None
            else DecisionConfiguration()
        )

        self._validator = (
            validator
            if validator is not None
            else DecisionValidator(self._configuration)
        )

        self._knowledge_provider = knowledge_provider

    @property
    def configuration(self) -> DecisionConfiguration:
        """
        Retorna a configuração utilizada pelo motor.
        """
        return self._configuration

    @property
    def validator(self) -> DecisionValidator:
        """
        Retorna o validador utilizado pelo motor.
        """
        return self._validator

    @property
    def knowledge_provider(self) -> object | None:
        """
        Retorna o provedor de conhecimento.
        """
        return self._knowledge_provider

    def execute(self) -> DecisionResult:
        """
        Executa o processo de tomada de decisão.

        Nesta implementação base, uma decisão simples é produzida apenas
        para validar o funcionamento da arquitetura do módulo.
        """

        action_plan = ActionPlan(
            action=Action.NOTIFY_OPERATOR,
            priority=Priority.medium(),
            reason=DecisionReason(
                title="Decisão padrão",
                description=(
                    "Nenhuma estratégia específica foi "
                    "configurada para o mecanismo de decisão."
                ),
            ),
        )

        decision = Decision(
            action_plan=action_plan,
            status=DecisionStatus.SUCCESS,
            confidence=1.0,
        )

        self._validator.validate(decision)

        return DecisionResult(decision=decision)

