"""
Tests — RollbackManager

M2.3 — Rollback

Testes unitários do RollbackManager.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.action_engine.models.action import Action
from src.action_engine.models.action_type import ActionType
from src.action_engine.rollback.rollback import Rollback
from src.action_engine.rollback.rollback_exception import (
    InvalidSnapshotError,
)
from src.action_engine.rollback.rollback_manager import (
    RollbackManager,
)
from src.action_engine.rollback.rollback_result import (
    RollbackResult,
)


class TestRollbackManager:
    """
    Testes do RollbackManager.
    """

    def test_rollback_returns_success_result(self):
        """
        rollback() deve retornar um RollbackResult de sucesso quando
        recebe um Rollback válido.
        """
        manager = RollbackManager()

        rollback = Rollback(
            action=Action(type=ActionType.GAIN),
            previous_state={"gain": -10.0},
        )

        result = manager.rollback(rollback)

        assert isinstance(result, RollbackResult)
        assert result.success is True
        assert result.message == "Rollback executed successfully."
        assert result.executor == "RollbackManager"

    def test_rollback_none_raises_invalid_snapshot_error(self):
        """
        rollback() deve lançar InvalidSnapshotError quando recebe None.
        """
        manager = RollbackManager()

        with pytest.raises(InvalidSnapshotError):
            manager.rollback(None)

    def test_repr(self):
        """
        __repr__ deve retornar a representação textual correta.
        """
        manager = RollbackManager()

        assert repr(manager) == "RollbackManager()"


