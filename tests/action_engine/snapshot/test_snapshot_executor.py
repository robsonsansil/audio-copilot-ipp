"""
Audio Copilot

M2.4 — SnapshotExecutor

Testes unitários do SnapshotExecutor.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.snapshot.snapshot_executor import SnapshotExecutor
from src.action_engine.snapshot.snapshot_manager import SnapshotManager
from src.action_engine.snapshot.snapshot_result import SnapshotResult


class TestSnapshotExecutor:
    """
    Testes do SnapshotExecutor.
    """

    def test_execute_returns_success_result(self):
        """
        execute() deve retornar SnapshotResult de sucesso.
        """
        manager = SnapshotManager()
        executor = SnapshotExecutor(manager)

        result = executor.execute({"gain": -3.0})

        assert isinstance(result, SnapshotResult)
        assert result.success is True
        assert result.message == "Snapshot created successfully."
        assert result.snapshot_id

    def test_repr(self):
        """
        __repr__ deve retornar a representação textual correta.
        """
        manager = SnapshotManager()
        executor = SnapshotExecutor(manager)

        assert (
            repr(executor)
            == "SnapshotExecutor(manager=SnapshotManager)"
        )


