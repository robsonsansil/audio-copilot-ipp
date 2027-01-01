"""
Audio Copilot

M2.3 — RollbackManager

Responsável por executar o processo de rollback utilizando um
Rollback previamente criado.

Nesta etapa (M2.3), a restauração é apenas simulada. O gerenciador
valida a existência do Rollback e retorna sucesso quando ele é válido.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.rollback.rollback import Rollback
from src.action_engine.rollback.rollback_exception import (
    InvalidSnapshotError,
)
from src.action_engine.rollback.rollback_result import RollbackResult


class RollbackManager:
    """
    Gerenciador responsável pela execução de Rollbacks.

    Responsabilidades
    -----------------
    - Validar o Rollback recebido.
    - Simular a restauração do estado anterior.
    - Não acessar diretamente a console.
    - Não executar regras de negócio.
    """

    def rollback(self, rollback: Rollback) -> RollbackResult:
        """
        Executa um Rollback previamente criado.

        Nesta etapa (M2.3), nenhuma comunicação com a console é
        realizada. A restauração é apenas simulada.

        Args:
            rollback:
                Rollback contendo o estado anterior.

        Returns:
            RollbackResult indicando o resultado da operação.

        Raises:
            InvalidSnapshotError:
                Caso o Rollback seja inexistente.
        """
        if rollback is None:
            raise InvalidSnapshotError("Rollback cannot be None.")

        return RollbackResult(
            success=True,
            message="Rollback executed successfully.",
            executor=self.__class__.__name__,
        )

    def __repr__(self) -> str:
        """
        Representação textual do RollbackManager.
        """
        return f"{self.__class__.__name__}()"

