"""
Audio Copilot
Action Engine - ActionResult

M2.1 — Models

Representa o resultado da execução de uma única Action.

Este modelo contém exclusivamente informações produzidas após a
execução de uma Action individual.

O resultado consolidado da execução de um ActionPlan será representado
futuramente pelo modelo ExecutionResult.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from src.action_engine.models.action_status import ActionStatus


@dataclass(frozen=True, slots=True)
class ActionResult:
    """
    Resultado da execução de uma única Action.

    Este objeto é produzido pelos Executors e descreve o resultado de
    apenas uma Action executada.

    O fluxo esperado é:

        Action
            ↓
        Executor
            ↓
        ActionResult
            ↓
        ExecutionResult (futuro)
            ↓
        Auditoria

    Attributes
    ----------
    action_id:
        Identificador da Action executada.

    plan_id:
        Identificador do ActionPlan ao qual a Action pertence.

    status:
        Estado final da Action após a execução.

    success:
        Indica se a execução foi concluída com sucesso.

    message:
        Mensagem descritiva do resultado.

    error:
        Informação complementar quando ocorrer falha.

    duration:
        Tempo total de execução em segundos.

    timestamp:
        Data e hora da conclusão da execução.

    rollback_executed:
        Indica se foi necessário executar rollback.

    executor:
        Nome do Executor responsável pela execução.

    driver:
        Nome do Driver utilizado para comunicação com a console.
    """

    #: Identificador da Action.
    action_id: str = ""

    #: Identificador do ActionPlan.
    plan_id: str | None = None

    #: Estado final da Action.
    status: ActionStatus = ActionStatus.PENDING

    #: Indica sucesso da execução.
    success: bool = False

    #: Mensagem descritiva.
    message: str = ""

    #: Mensagem de erro (quando existir).
    error: str = ""

    #: Tempo de execução (segundos).
    duration: float = 0.0

    #: Data e hora da conclusão.
    timestamp: datetime = field(default_factory=datetime.now)

    #: Indica se houve rollback.
    rollback_executed: bool = False

    #: Executor responsável.
    executor: str = ""

    #: Driver utilizado.
    driver: str = ""

    def __repr__(self) -> str:
        """
        Retorna uma representação resumida do ActionResult.
        """
        return (
            "ActionResult("
            f"action_id={self.action_id!r}, "
            f"plan_id={self.plan_id!r}, "
            f"status={self.status.value!r}, "
            f"success={self.success}, "
            f"duration={self.duration:.3f}, "
            f"rollback_executed={self.rollback_executed}, "
            f"executor={self.executor!r}, "
            f"driver={self.driver!r})"
        )

