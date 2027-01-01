"""
Audio Copilot

M2.4 — SnapshotResult

Testes unitários da classe SnapshotResult.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.snapshot.snapshot_result import SnapshotResult


class TestSnapshotResult:
    """
    Testes da classe SnapshotResult.
    """

    def test_creates_success_result(self):
        """
        Deve criar um SnapshotResult de sucesso.
        """
        result = SnapshotResult(
            success=True,
            message="Snapshot created successfully.",
            snapshot_id="snapshot-001",
        )

        assert result.success is True
        assert result.message == "Snapshot created successfully."
        assert result.snapshot_id == "snapshot-001"

    def test_creates_failure_result(self):
        """
        Deve criar um SnapshotResult de falha.
        """
        result = SnapshotResult(
            success=False,
            message="Snapshot creation failed.",
            snapshot_id="",
        )

        assert result.success is False
        assert result.message == "Snapshot creation failed."
        assert result.snapshot_id == ""

    def test_repr(self):
        """
        __repr__ deve conter o nome da classe, o status e o snapshot_id.
        """
        result = SnapshotResult(
            success=True,
            message="OK",
            snapshot_id="snapshot-123",
        )

        representation = repr(result)

        assert "SnapshotResult" in representation
        assert "success=True" in representation
        assert "snapshot-123" in representation


