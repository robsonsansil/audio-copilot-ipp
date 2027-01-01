"""
Audio Copilot

Tests — SceneExecutor
"""

from __future__ import annotations

from src.action_engine.executors.scene_executor import SceneExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


class TestSceneExecutor:
    """
    Testes do SceneExecutor.
    """

    def test_supports_returns_true_for_scene_action(self):
        """
        Deve suportar ações do tipo SCENE.
        """
        executor = SceneExecutor()

        action = Action(type=ActionType.SCENE)

        assert executor.supports(action) is True

    def test_supports_returns_false_for_other_action_type(self):
        """
        Não deve suportar outros tipos de ação.
        """
        executor = SceneExecutor()

        action = Action(type=ActionType.GAIN)

        assert executor.supports(action) is False

    def test_execute_returns_success_result(self):
        """
        execute() deve retornar ActionResult de sucesso.
        """
        executor = SceneExecutor()

        action = Action(type=ActionType.SCENE)

        result = executor.execute(action)

        assert isinstance(result, ActionResult)
        assert result.success is True
        assert result.message == "Scene action executed successfully."
        assert result.executor == "SceneExecutor"

    def test_repr(self):
        """
        __repr__ deve utilizar o nome da classe.
        """
        executor = SceneExecutor()

        assert repr(executor) == "SceneExecutor()"


