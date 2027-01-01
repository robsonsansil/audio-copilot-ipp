"""
Testes unitários para HealthResult.

Audio Copilot

I-110.9 — HealthResult

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.health_result import HealthResult


class TestHealthResult:
    """
    Testes da classe HealthResult.
    """

    def test_creates_success_result(self) -> None:
        """
        Deve criar um resultado de sucesso corretamente.
        """
        result = HealthResult(
            success=True,
            message="Health initialized successfully.",
            health_id="health-001",
        )

        assert result.success is True
        assert result.message == "Health initialized successfully."
        assert result.health_id == "health-001"

    def test_creates_failure_result(self) -> None:
        """
        Deve criar um resultado de falha corretamente.
        """
        result = HealthResult(
            success=False,
            message="Health initialization failed.",
            health_id="health-002",
        )

        assert result.success is False
        assert result.message == "Health initialization failed."
        assert result.health_id == "health-002"

    def test_repr(self) -> None:
        """
        Deve gerar uma representação textual válida.
        """
        result = HealthResult(
            success=True,
            message="OK",
            health_id="health-123",
        )

        representation = repr(result)

        assert "HealthResult" in representation
        assert "success=True" in representation
        assert "health-123" in representation
