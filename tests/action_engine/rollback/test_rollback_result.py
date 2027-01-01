"""
Audio Copilot

M2.3 — RollbackResult

Testes unitários da classe RollbackResult.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.rollback.rollback_result import RollbackResult


class TestRollbackResult:
    """
    Testes da classe RollbackResult.
    """

    def test_creates_success_result(self):
        """
        Deve criar corretamente um RollbackResult de sucesso.
        """
        result = RollbackResult(
            success=True,
            message="Rollback executed successfully.",
            executor="GainRollbackExecutor",
        )

        assert result.success is True
        assert result.message == "Rollback executed successfully."
        assert result.executor == "GainRollbackExecutor"

    def test_creates_failure_result(self):
        """
        Deve criar corretamente um RollbackResult de falha.
        """
        result = RollbackResult(
            success=False,
            message="Rollback failed.",
            executor="GainRollbackExecutor",
        )

        assert result.success is False
        assert result.message == "Rollback failed."
        assert result.executor == "GainRollbackExecutor"

    def test_repr(self):
        """
        Deve retornar uma representação textual válida.
        """
        result = RollbackResult(
            success=True,
            message="OK",
            executor="GainRollbackExecutor",
        )

        representation = repr(result)

        assert "RollbackResult" in representation
        assert "success=True" in representation
        assert "GainRollbackExecutor" in representation


