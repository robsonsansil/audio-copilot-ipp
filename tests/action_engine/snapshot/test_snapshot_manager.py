"""
Audio Copilot

M2.4 — SnapshotManager

Testes unitários do SnapshotManager.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.action_engine.snapshot.snapshot_exception import (
    InvalidStateError,
)
from src.action_engine.snapshot.snapshot_manager import SnapshotManager
from src.action_engine.snapshot.snapshot_result import SnapshotResult


class TestSnapshotManager:
    """
    Testes do SnapshotManager.
    """

    def test_create_returns_success_result(self):
        """
        create() deve retornar SnapshotResult de sucesso.
        """
        manager = SnapshotManager()

        result = manager.create({"gain": -3.0})

        assert isinstance(result, SnapshotResult)
        assert result.success is True
        assert result.message == "Snapshot created successfully."
        assert result.snapshot_id

    def test_create_none_raises_invalid_state_error(self):
        """
        Deve lançar InvalidStateError quando o estado for None.
        """
        manager = SnapshotManager()

        with pytest.raises(InvalidStateError):
            manager.create(None)

    def test_repr(self):
        """
        __repr__ deve retornar a representação textual correta.
        """
        manager = SnapshotManager()

        assert repr(manager) == "SnapshotManager()"


