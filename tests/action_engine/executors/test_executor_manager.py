"""
Audio Copilot

M2.2 — ExecutorManager

Testes unitários do ExecutorManager.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.action_engine.executors.executor import Executor
from src.action_engine.executors.executor_exception import (
    ExecutorNotFoundError,
)
from src.action_engine.executors.executor_manager import ExecutorManager
from src.action_engine.models.action import Action
from src.action_engine.models.action_type import ActionType


class DummyExecutor(Executor):
    """
    Executor de apoio utilizado nos testes.
    """

    def __init__(self, supported_type: ActionType):
        self.supported_type = supported_type

    def supports(self, action: Action) -> bool:
        return action.type is self.supported_type

    def execute(self, action: Action):
        return None


class TestExecutorManager:
    """
    Testes do ExecutorManager.
    """

    def test_returns_matching_executor(self):
        """
        Deve retornar o Executor compatível.
        """
        gain_executor = DummyExecutor(ActionType.GAIN)
        eq_executor = DummyExecutor(ActionType.EQ)

        manager = ExecutorManager([gain_executor, eq_executor])

        action = Action(type=ActionType.GAIN)

        assert manager.get_executor(action) is gain_executor

    def test_returns_second_matching_executor(self):
        """
        Deve localizar o Executor correto mesmo quando ele não é
        o primeiro da lista.
        """
        gain_executor = DummyExecutor(ActionType.GAIN)
        eq_executor = DummyExecutor(ActionType.EQ)

        manager = ExecutorManager([gain_executor, eq_executor])

        action = Action(type=ActionType.EQ)

        assert manager.get_executor(action) is eq_executor

    def test_raises_when_executor_not_found(self):
        """
        Deve lançar ExecutorNotFoundError quando nenhum Executor
        suporta a Action.
        """
        manager = ExecutorManager([])

        action = Action(type=ActionType.GAIN)

        with pytest.raises(ExecutorNotFoundError):
            manager.get_executor(action)

    def test_len_returns_registered_executor_count(self):
        """
        __len__ deve retornar a quantidade de Executors registrados.
        """
        manager = ExecutorManager(
            [
                DummyExecutor(ActionType.GAIN),
                DummyExecutor(ActionType.EQ),
            ]
        )

        assert len(manager) == 2

    def test_repr(self):
        """
        __repr__ deve retornar uma representação textual do objeto.
        """
        manager = ExecutorManager(
            [
                DummyExecutor(ActionType.GAIN),
            ]
        )

        assert repr(manager) == "ExecutorManager(executors=1)"


