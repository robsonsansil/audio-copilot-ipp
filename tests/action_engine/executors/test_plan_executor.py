"""
Audio Copilot

Tests — PlanExecutor

M2.2 — PlanExecutor

Testes unitários do PlanExecutor.
"""

from __future__ import annotations

import pytest

from action_engine.executors.executor import Executor
from action_engine.executors.executor_manager import ExecutorManager
from action_engine.executors.plan_executor import PlanExecutor
from action_engine.models.action import Action
from action_engine.models.action_plan import ActionPlan
from action_engine.models.action_result import ActionResult
from action_engine.models.action_type import ActionType


class DummyGainExecutor(Executor):
    """
    Executor fictício utilizado nos testes.
    """

    def supports(self, action: Action) -> bool:
        return action.type is ActionType.GAIN

    def execute(self, action: Action) -> ActionResult:
        return ActionResult(
            success=True,
            message="Gain executed.",
            executor=self.__class__.__name__,
        )


class DummyMuteExecutor(Executor):
    """
    Executor fictício utilizado nos testes.
    """

    def supports(self, action: Action) -> bool:
        return action.type is ActionType.MUTE

    def execute(self, action: Action) -> ActionResult:
        return ActionResult(
            success=True,
            message="Mute executed.",
            executor=self.__class__.__name__,
        )


class TestPlanExecutor:
    """
    Testes do PlanExecutor.
    """

    def test_execute_single_action(self):
        """
        Deve executar um plano contendo apenas uma Action.
        """
        manager = ExecutorManager([DummyGainExecutor()])
        executor = PlanExecutor(manager)

        plan = ActionPlan(
            actions=[
                Action(type=ActionType.GAIN),
            ]
        )

        result = executor.execute(plan)

        assert result.success is True
        assert result.message == "Gain executed."
        assert result.executor == "DummyGainExecutor"

    def test_execute_multiple_actions_returns_last_result(self):
        """
        Deve executar todas as Actions e retornar o resultado da última.
        """
        manager = ExecutorManager(
            [
                DummyGainExecutor(),
                DummyMuteExecutor(),
            ]
        )

        executor = PlanExecutor(manager)

        plan = ActionPlan(
            actions=[
                Action(type=ActionType.GAIN),
                Action(type=ActionType.MUTE),
            ]
        )

        result = executor.execute(plan)

        assert result.success is True
        assert result.message == "Mute executed."
        assert result.executor == "DummyMuteExecutor"

    def test_execute_empty_plan_raises_value_error(self):
        """
        Deve lançar ValueError quando o plano não possuir Actions.
        """
        manager = ExecutorManager([])

        executor = PlanExecutor(manager)

        plan = ActionPlan(actions=[])

        with pytest.raises(ValueError):
            executor.execute(plan)

    def test_repr(self):
        """
        __repr__ deve retornar a representação textual do executor.
        """
        manager = ExecutorManager(
            [
                DummyGainExecutor(),
                DummyMuteExecutor(),
            ]
        )

        executor = PlanExecutor(manager)

        assert repr(executor) == "PlanExecutor(executors=2)"


