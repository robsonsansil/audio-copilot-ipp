"""
Audio Copilot IPP

M2.2 — SnapshotExecutor

Executor responsável por criar e restaurar snapshots.

Este executor executa exclusivamente ações do tipo SNAPSHOT.
Nenhuma validação de negócio é realizada nesta camada.

Autor: Audio Copilot IPP
"""

from __future__ import annotations

from src.action_engine.executors.executor import Executor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


class SnapshotExecutor(Executor):
    """Executor responsável por ações de Snapshot."""

    def supports(self, action: Action) -> bool:
        """
        Verifica se este executor suporta a ação.

        Args:
            action: ação recebida.

        Returns:
            True quando a ação é do tipo SNAPSHOT.
        """
        return action.type is ActionType.SNAPSHOT

    def execute(self, action: Action) -> ActionResult:
        """
        Executa uma ação de Snapshot.

        Nesta etapa (M2.2) nenhuma comunicação com a console é realizada.
        O executor apenas retorna um ActionResult indicando sucesso da
        simulação da execução.

        Args:
            action: ação previamente validada.

        Returns:
            ActionResult contendo o resultado da execução.
        """
        return ActionResult(
            success=True,
            message="Snapshot action executed successfully.",
            executor=self.__class__.__name__,
        )

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}()"