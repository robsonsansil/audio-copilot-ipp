"""
Audio Copilot

M2.2 — PlanExecutor

Responsável por executar um ActionPlan utilizando os Executors
registrados no ExecutorManager.

Nesta etapa (M2.2), a execução é apenas simulada. Cada Action é
encaminhada ao Executor correspondente e o resultado da última
execução é retornado.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.executors.executor_manager import ExecutorManager
from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.models.action_result import ActionResult


class PlanExecutor:
    """
    Executor responsável por executar um ActionPlan.

    Responsabilidades
    -----------------
    - Percorrer as Actions do plano na ordem definida.
    - Solicitar ao ExecutorManager o Executor apropriado.
    - Delegar a execução de cada Action.
    - Não validar regras de negócio.
    - Não acessar diretamente a console.
    """

    def __init__(self, executor_manager: ExecutorManager) -> None:
        """
        Inicializa o PlanExecutor.

        Args:
            executor_manager:
                Gerenciador responsável por localizar os Executors.
        """
        self._executor_manager = executor_manager

    def execute(self, plan: ActionPlan) -> ActionResult:
        """
        Executa todas as Actions de um ActionPlan.

        Nesta etapa (M2.2) a execução é sequencial e simulada.
        O resultado da última Action executada é retornado.

        Args:
            plan:
                Plano de ações previamente aprovado.

        Returns:
            ActionResult da última Action executada.

        Raises:
            ValueError:
                Caso o ActionPlan não contenha Actions.
        """
        if not plan.actions:
            raise ValueError("ActionPlan contains no actions.")

        result: ActionResult | None = None

        for action in plan.actions:
            executor = self._executor_manager.get_executor(action)
            result = executor.execute(action)

        return result

    def __repr__(self) -> str:
        """
        Representação textual do executor de planos.
        """
        return (
            f"{self.__class__.__name__}"
            f"(executors={len(self._executor_manager)})"
        )

