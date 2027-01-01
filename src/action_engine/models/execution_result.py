"""
Audio Copilot
Action Engine - ExecutionResult

M2.1 — Models

Representa o resultado consolidado da execução de um ActionPlan.

Enquanto ActionResult descreve o resultado de uma única Action,
ExecutionResult representa o resultado final produzido pelo Action
Engine após a execução completa de um ActionPlan.

Este módulo contém exclusivamente os dados do resultado consolidado.

Nenhuma lógica de execução, validação, rollback ou comunicação com a
console deverá ser implementada neste módulo.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from src.action_engine.models.action_result import ActionResult


@dataclass(frozen=True, slots=True)
class ExecutionResult:
    """
    Resultado consolidado da execução de um ActionPlan.

    Este objeto é produzido pelo Action Engine após executar todas as
    Actions pertencentes a um ActionPlan.

    Fluxo arquitetural:

        Evidence
            ↓
        Decision Engine
            ↓
        Decision
            ↓
        ActionPlan
            ↓
        Safety Engine
            ↓
        SafetyResult
            ↓
        Action Engine
            ↓
        ActionResult(s)
            ↓
        ExecutionResult
            ↓
        Auditoria

    Attributes
    ----------
    plan_id:
        Identificador do ActionPlan executado.

    success:
        Indica se o plano foi executado com sucesso.

    total_actions:
        Quantidade total de Actions.

    executed_actions:
        Quantidade de Actions executadas com sucesso.

    failed_actions:
        Quantidade de Actions que falharam.

    skipped_actions:
        Quantidade de Actions ignoradas.

    rollback_executed:
        Indica se ocorreu rollback durante a execução.

    started_at:
        Data e hora de início da execução.

    finished_at:
        Data e hora de término da execução.

    duration:
        Tempo total de execução em segundos.

    action_results:
        Resultado individual de cada Action pertencente ao plano.
    """

    #: Identificador do ActionPlan.
    plan_id: str = ""

    #: Indica sucesso geral da execução.
    success: bool = False

    #: Total de Actions.
    total_actions: int = 0

    #: Actions executadas com sucesso.
    executed_actions: int = 0

    #: Actions que falharam.
    failed_actions: int = 0

    #: Actions ignoradas.
    skipped_actions: int = 0

    #: Indica ocorrência de rollback.
    rollback_executed: bool = False

    #: Início da execução.
    started_at: datetime = field(default_factory=datetime.now)

    #: Término da execução.
    finished_at: datetime = field(default_factory=datetime.now)

    #: Tempo total da execução.
    duration: float = 0.0

    #: Resultado individual das Actions.
    action_results: tuple[ActionResult, ...] = field(default_factory=tuple)

    @property
    def completed_actions(self) -> int:
        """
        Retorna a quantidade de Actions concluídas.

        Atualmente corresponde às Actions executadas com sucesso.
        """
        return self.executed_actions

    def __repr__(self) -> str:
        """
        Retorna uma representação resumida do ExecutionResult.
        """
        return (
            "ExecutionResult("
            f"plan_id={self.plan_id!r}, "
            f"success={self.success}, "
            f"total_actions={self.total_actions}, "
            f"executed_actions={self.executed_actions}, "
            f"failed_actions={self.failed_actions}, "
            f"rollback_executed={self.rollback_executed})"
        )

