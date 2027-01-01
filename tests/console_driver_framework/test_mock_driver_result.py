"""
Testes unitários do MockDriverResult.

Audio Copilot

I-110.10 — MockDriverResult
"""

from __future__ import annotations

from src.console_driver_framework.mock_driver_result import (
    MockDriverResult,
)


class TestMockDriverResult:
    """
    Testes da classe MockDriverResult.
    """

    def test_creates_success_result(self) -> None:
        """
        Deve criar um resultado de sucesso corretamente.
        """
        result = MockDriverResult(
            success=True,
            message="MockDriver initialized successfully.",
            driver_id="driver-001",
        )

        assert result.success is True
        assert (
            result.message
            == "MockDriver initialized successfully."
        )
        assert result.driver_id == "driver-001"

    def test_creates_failure_result(self) -> None:
        """
        Deve criar um resultado de falha corretamente.
        """
        result = MockDriverResult(
            success=False,
            message="Initialization failed.",
            driver_id="driver-002",
        )

        assert result.success is False
        assert result.message == "Initialization failed."
        assert result.driver_id == "driver-002"

    def test_repr(self) -> None:
        """
        Deve retornar uma representação textual válida.
        """
        result = MockDriverResult(
            success=True,
            message="OK",
            driver_id="driver-123",
        )

        representation = repr(result)

        assert representation.startswith(
            "MockDriverResult("
        )
        assert "success=True" in representation
        assert "driver_id='driver-123'" in representation
