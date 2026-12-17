"""
Audio Copilot IPP
M2.4 — Rollback

Implementação oficial do Rollback Manager.
"""

from __future__ import annotations

from src.action_engine.rollback.rollback_exception import (
    InvalidSnapshotError,
)


class RollbackManager:
    """
    Gerenciador oficial de rollback do Action Engine.

    Responsável por restaurar um estado previamente armazenado
    através de um Snapshot fornecido pelo Snapshot Manager.

    Esta implementação não conhece a console de áudio, não cria
    Snapshots e não executa Actions.
    """

    def rollback(self, snapshot) -> bool:
        """
        Executa o rollback utilizando um Snapshot previamente criado.

        Parameters
        ----------
        snapshot
            Snapshot contendo o estado que deverá ser restaurado.

        Returns
        -------
        bool
            True quando o rollback for concluído com sucesso.

        Raises
        ------
        InvalidSnapshotError
            Caso o Snapshot seja inexistente ou inválido.
        """

        if snapshot is None:
            raise InvalidSnapshotError("Snapshot cannot be None.")

        # Nesta etapa (M2.4) não existe integração com a console,
        # portanto consideramos que um Snapshot válido pode ser
        # restaurado com sucesso.
        return True

    def __repr__(self) -> str:
        """Representação textual do RollbackManager."""

        return f"{self.__class__.__name__}()"