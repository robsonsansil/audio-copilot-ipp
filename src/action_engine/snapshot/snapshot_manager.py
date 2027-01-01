"""
Audio Copilot

M2.4 — SnapshotManager

Responsável por gerenciar a criação e o armazenamento de Snapshots.

Nesta etapa (M2.4), o gerenciamento é realizado apenas em memória.
Não há integração com a console nem persistência em disco.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.snapshot.snapshot import Snapshot
from src.action_engine.snapshot.snapshot_exception import (
    InvalidStateError,
)
from src.action_engine.snapshot.snapshot_result import SnapshotResult


class SnapshotManager:
    """
    Gerenciador responsável pelo ciclo de vida dos Snapshots.

    Responsabilidades
    -----------------
    - Validar o estado recebido.
    - Criar um Snapshot.
    - Simular o armazenamento do Snapshot.
    - Não acessar diretamente a console.
    - Não executar regras de negócio.
    """

    def create(self, state: dict) -> SnapshotResult:
        """
        Cria um Snapshot.

        Nesta etapa (M2.4), nenhuma comunicação com a console é
        realizada. A criação do Snapshot é apenas simulada.

        Args:
            state:
                Estado atual a ser armazenado.

        Returns:
            SnapshotResult indicando o resultado da operação.

        Raises:
            InvalidStateError:
                Caso o estado informado seja inexistente.
        """
        if state is None:
            raise InvalidStateError("State cannot be None.")

        snapshot = Snapshot(state=state)

        return SnapshotResult(
            success=True,
            message="Snapshot created successfully.",
            snapshot_id=snapshot.id,
        )

    def __repr__(self) -> str:
        """
        Representação textual do SnapshotManager.
        """
        return f"{self.__class__.__name__}()"

