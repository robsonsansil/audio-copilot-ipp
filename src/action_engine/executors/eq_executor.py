"""
Audio Copilot

M2.2 — EQExecutor

Executor responsável pela execução de alterações de equalização.
"""

from __future__ import annotations

from src.action_engine.executors.executor import Executor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


class EQExecutor(Executor):
    """
    Executor responsável pela execução de ações de equalização.

    Responsabilidades
    -----------------
    - Executar alterações de equalização previamente validadas.
    - Não realizar validações.
    - Não consultar a Knowledge API.
    - Não acessar a console diretamente (nesta etapa).
    """

    def supports(self, action: Action) -> bool:
        """
        Verifica se a Action é suportada por este executor.

        Parameters
        ----------
        action : Action
            A ação a ser analisada.

        Returns
        -------
        bool
            True se o tipo da ação for EQ.
        """
        return action.type is ActionType.EQ

    def execute(self, action: Action) -> ActionResult:
        """
        Executa uma ação de equalização.

        Nesta etapa do projeto o executor ainda não possui integração
        com a console de áudio. A execução é apenas simulada.

        Parameters
        ----------
        action : Action
            A ação previamente validada.

        Returns
        -------
        ActionResult
            Resultado da execução.
        """
        return ActionResult(
            success=True,
            message="EQ action executed successfully.",
            executor=self.__class__.__name__,
        )

    def __repr__(self) -> str:
        """
        Representação textual do executor.
        """
        return f"{self.__class__.__name__}()"

