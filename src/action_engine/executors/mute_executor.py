"""
Audio Copilot

M2.2 — MuteExecutor

Executor responsável por mutar e desmutar canais.

Este executor executa exclusivamente ações do tipo MUTE.
Nenhuma validação de negócio é realizada nesta camada.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.executors.executor import Executor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


class MuteExecutor(Executor):
    """
    Executor responsável por ações de Mute.
    """

    def supports(self, action: Action) -> bool:
        """
        Verifica se este executor suporta a ação.

        Args:
            action: ação recebida.

        Returns:
            True quando a ação é do tipo MUTE.
        """
        return action.type is ActionType.MUTE

    def execute(self, action: Action) -> ActionResult:
        """
        Executa uma ação de Mute.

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
            message="Mute action executed successfully.",
            executor=self.__class__.__name__,
        )

    def __repr__(self) -> str:
        """
        Representação textual do executor.
        """
        return f"{self.__class__.__name__}()"

