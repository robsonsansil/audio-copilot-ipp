"""
Audio Copilot

M2.2 — GateExecutor

Executor responsável por aplicar configurações de Gate.

Este executor executa exclusivamente ações do tipo GATE.
Nenhuma validação de negócio é realizada nesta camada.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.executors.executor import Executor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


class GateExecutor(Executor):
    """
    Executor responsável por ações de Gate.
    """

    def supports(self, action: Action) -> bool:
        """
        Verifica se este executor suporta a ação.

        Args:
            action: ação recebida.

        Returns:
            True quando a ação é do tipo GATE.
        """
        return action.type is ActionType.GATE

    def execute(self, action: Action) -> ActionResult:
        """
        Executa uma ação de Gate.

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
            message="Gate action executed successfully.",
            executor=self.__class__.__name__,
        )

    def __repr__(self) -> str:
        """
        Representação textual do executor.
        """
        return f"{self.__class__.__name__}()"

