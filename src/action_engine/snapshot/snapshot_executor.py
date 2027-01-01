"""
Audio Copilot

M2.4 — SnapshotExecutor

Responsável por criar Snapshots utilizando o SnapshotManager.

Nesta etapa (M2.4), a criação é apenas simulada. O SnapshotExecutor
delegará a operação ao SnapshotManager e retornará o resultado da
criação do Snapshot.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.snapshot.snapshot_manager import SnapshotManager
from src.action_engine.snapshot.snapshot_result import SnapshotResult


class SnapshotExecutor:
    """
    Executor responsável pela criação de Snapshots.

    Responsabilidades
    -----------------
    - Receber o estado atual da console.
    - Delegar a criação ao SnapshotManager.
    - Não validar regras de negócio.
    - Não acessar diretamente a console.
    """

    def __init__(self, snapshot_manager: SnapshotManager) -> None:
        """
        Inicializa o SnapshotExecutor.

        Args:
            snapshot_manager:
                Gerenciador responsável pela criação dos Snapshots.
        """
        self._snapshot_manager = snapshot_manager

    def execute(self, state: dict) -> SnapshotResult:
        """
        Cria um Snapshot.

        Nesta etapa (M2.4), a execução consiste apenas em delegar a
        operação ao SnapshotManager.

        Args:
            state:
                Estado atual da console ou do recurso.

        Returns:
            SnapshotResult contendo o resultado da operação.
        """
        return self._snapshot_manager.create(state)

    def __repr__(self) -> str:
        """
        Representação textual do SnapshotExecutor.
        """
        return (
            f"{self.__class__.__name__}"
            f"(manager={self._snapshot_manager.__class__.__name__})"
        )

