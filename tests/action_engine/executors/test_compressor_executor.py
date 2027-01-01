"""
Audio Copilot

Tests — CompressorExecutor
"""

from __future__ import annotations

from src.action_engine.executors.compressor_executor import CompressorExecutor
from src.action_engine.models.action import Action
from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_type import ActionType


class TestCompressorExecutor:
    """
    Testes do CompressorExecutor.
    """

    def test_supports_returns_true_for_compressor_action(self):
        """
        Deve suportar ações do tipo COMPRESSOR.
        """
        executor = CompressorExecutor()

        action = Action(type=ActionType.COMPRESSOR)

        assert executor.supports(action) is True

    def test_supports_returns_false_for_other_action_type(self):
        """
        Não deve suportar outros tipos de ação.
        """
        executor = CompressorExecutor()

        action = Action(type=ActionType.GAIN)

        assert executor.supports(action) is False

    def test_execute_returns_success_result(self):
        """
        execute() deve retornar ActionResult de sucesso.
        """
        executor = CompressorExecutor()

        action = Action(type=ActionType.COMPRESSOR)

        result = executor.execute(action)

        assert isinstance(result, ActionResult)
        assert result.success is True
        assert result.message == "Compressor action executed successfully."
        assert result.executor == "CompressorExecutor"

    def test_repr(self):
        """
        __repr__ deve utilizar o nome da classe.
        """
        executor = CompressorExecutor()

        assert repr(executor) == "CompressorExecutor()"


