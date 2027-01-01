"""
Audio Copilot

M2.3 — Rollback

Testes unitários da classe Rollback.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.models.action import Action
from src.action_engine.models.action_type import ActionType
from src.action_engine.rollback.rollback import Rollback


class TestRollback:
    """
    Testes da classe Rollback.
    """

    def test_creates_rollback(self):
        """
        Deve criar um Rollback corretamente.
        """
        action = Action(type=ActionType.GAIN)

        rollback = Rollback(
            action=action,
            previous_state={"gain": -10.0},
        )

        assert rollback.action is action
        assert rollback.previous_state == {"gain": -10.0}
        assert isinstance(rollback.id, str)
        assert rollback.id != ""

    def test_generates_unique_ids(self):
        """
        Cada Rollback deve possuir um ID único.
        """
        action = Action(type=ActionType.GAIN)

        rollback1 = Rollback(
            action=action,
            previous_state={},
        )

        rollback2 = Rollback(
            action=action,
            previous_state={},
        )

        assert rollback1.id != rollback2.id

    def test_repr(self):
        """
        Deve retornar uma representação textual válida.
        """
        action = Action(type=ActionType.GAIN)

        rollback = Rollback(
            action=action,
            previous_state={},
        )

        representation = repr(rollback)

        assert "Rollback" in representation
        assert rollback.id in representation
        assert "GAIN" in representation


