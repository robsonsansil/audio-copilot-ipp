"""
Audio Copilot

M2.3 — RollbackExecutor

Responsável por executar um Rollback utilizando o RollbackManager.

Nesta etapa (M2.3), a execução é apenas simulada. O RollbackExecutor
delegará a restauração ao RollbackManager e retornará o resultado da
operação.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.rollback.rollback import Rollback
from src.action_engine.rollback.rollback_manager import RollbackManager
from src.action_engine.rollback.rollback_result import RollbackResult


class RollbackExecutor:
    """
    Executor responsável pela execução de Rollbacks.

    Responsabilidades
    -----------------
    - Receber um Rollback previamente criado.
    - Delegar a restauração ao RollbackManager.
    - Não validar regras de negócio.
    - Não acessar diretamente a console.
    """

    def __init__(self, rollback_manager: RollbackManager) -> None:
        """
        Inicializa o RollbackExecutor.

        Args:
            rollback_manager:
                Gerenciador responsável por executar o rollback.
        """
        self._rollback_manager = rollback_manager

    def execute(self, rollback: Rollback) -> RollbackResult:
        """
        Executa um Rollback.

        Nesta etapa (M2.3), a execução consiste apenas em delegar a
        operação ao RollbackManager.

        Args:
            rollback:
                Rollback previamente criado.

        Returns:
            RollbackResult contendo o resultado da operação.
        """
        return self._rollback_manager.rollback(rollback)

    def __repr__(self) -> str:
        """
        Representação textual do RollbackExecutor.
        """
        return (
            f"{self.__class__.__name__}"
            f"(manager={self._rollback_manager.__class__.__name__})"
        )

