"""
Audio Copilot IPP
Action Engine - M2.6 Snapshot Manager

snapshot_manager.py

Implementa o gerenciador oficial de Snapshots do Action Engine.

O SnapshotManager é responsável exclusivamente pelo ciclo de vida
dos Snapshots utilizados durante a execução das Actions.

Autor: Audio Copilot IPP
"""

from __future__ import annotations

from typing import Dict

from .snapshot import Snapshot
from .snapshot_exception import SnapshotError


class SnapshotManager:
    """
    Gerencia o ciclo de vida dos Snapshots.

    Responsabilidades
    -----------------
    - criar Snapshots;
    - armazenar Snapshots temporários;
    - localizar Snapshots;
    - confirmar Snapshots;
    - descartar Snapshots.

    Esta classe não executa Actions, não realiza Rollback,
    não registra auditoria e não realiza validações.
    """

    def __init__(self) -> None:
        """
        Inicializa um SnapshotManager vazio.
        """
        self._snapshots: Dict[str, Snapshot] = {}

    def create(self, snapshot: Snapshot) -> None:
        """
        Registra um novo Snapshot.

        Parameters
        ----------
        snapshot:
            Snapshot a ser armazenado.

        Raises
        ------
        SnapshotError
            Caso o objeto informado não seja um Snapshot.
        """
        if not isinstance(snapshot, Snapshot):
            raise SnapshotError("Invalid Snapshot.")

        self._snapshots[snapshot.snapshot_id] = snapshot

    def get(self, snapshot_id: str) -> Snapshot:
        """
        Recupera um Snapshot armazenado.

        Parameters
        ----------
        snapshot_id:
            Identificador do Snapshot.

        Returns
        -------
        Snapshot

        Raises
        ------
        SnapshotError
            Caso o Snapshot não exista.
        """
        try:
            return self._snapshots[snapshot_id]
        except KeyError as exc:
            raise SnapshotError("Snapshot not found.") from exc

    def confirm(self, snapshot_id: str) -> None:
        """
        Confirma um Snapshot.

        Após a confirmação, o Snapshot deixa de fazer parte
        dos Snapshots temporários.

        Parameters
        ----------
        snapshot_id:
            Identificador do Snapshot.

        Raises
        ------
        SnapshotError
            Caso o Snapshot não exista.
        """
        if snapshot_id not in self._snapshots:
            raise SnapshotError("Snapshot not found.")

        del self._snapshots[snapshot_id]

    def discard(self, snapshot_id: str) -> None:
        """
        Descarta um Snapshot.

        Parameters
        ----------
        snapshot_id:
            Identificador do Snapshot.

        Raises
        ------
        SnapshotError
            Caso o Snapshot não exista.
        """
        if snapshot_id not in self._snapshots:
            raise SnapshotError("Snapshot not found.")

        del self._snapshots[snapshot_id]

    def size(self) -> int:
        """
        Retorna a quantidade de Snapshots armazenados.

        Returns
        -------
        int
        """
        return len(self._snapshots)

    def __repr__(self) -> str:
        """
        Retorna a representação textual do SnapshotManager.
        """
        return f"SnapshotManager(snapshots={self.size()})"