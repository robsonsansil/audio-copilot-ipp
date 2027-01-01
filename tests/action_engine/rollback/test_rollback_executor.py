"""
Tests — RollbackExecutor

M2.3 — Rollback

Testes unitários do RollbackExecutor.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.models.action import Action
from src.action_engine.models.action_type import ActionType
from src.action_engine.rollback.rollback import Rollback
from src.action_engine.rollback.rollback_executor import (
    RollbackExecutor,
)
from src.action_engine.rollback.rollback_manager import (
    RollbackManager,
)
from src.action_engine.rollback.rollback_result import (
    RollbackResult,
)


class TestRollbackExecutor:
    """
    Testes do RollbackExecutor.
    """

    def test_execute_returns_success_result(self):
        """
        execute() deve retornar um RollbackResult de sucesso.
        """
        manager = RollbackManager()
        executor = RollbackExecutor(manager)

        rollback = Rollback(
            action=Action(type=ActionType.GAIN),
            previous_state={"gain": -10.0},
        )

        result = executor.execute(rollback)

        assert isinstance(result, RollbackResult)
        assert result.success is True
        assert result.message == "Rollback executed successfully."
        assert result.executor == "RollbackManager"

    def test_repr(self):
        """
        __repr__ deve retornar a representação textual correta.
        """
        manager = RollbackManager()
        executor = RollbackExecutor(manager)

        assert (
            repr(executor)
            == "RollbackExecutor(manager=RollbackManager)"
        )


