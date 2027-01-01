"""
Testes unitários para TransportResult.

Audio Copilot

I-110.7 — TransportResult

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.transport_result import (
    TransportResult,
)


class TestTransportResult:
    """
    Testes da classe TransportResult.
    """

    def test_creates_success_result(self) -> None:
        """
        Deve criar um resultado de sucesso corretamente.
        """
        result = TransportResult(
            success=True,
            message="Transport initialized successfully.",
            transport_id="transport-001",
        )

        assert result.success is True
        assert (
            result.message
            == "Transport initialized successfully."
        )
        assert result.transport_id == "transport-001"

    def test_creates_failure_result(self) -> None:
        """
        Deve criar um resultado de falha corretamente.
        """
        result = TransportResult(
            success=False,
            message="Transport initialization failed.",
            transport_id="transport-002",
        )

        assert result.success is False
        assert (
            result.message
            == "Transport initialization failed."
        )
        assert result.transport_id == "transport-002"

    def test_repr(self) -> None:
        """
        Deve gerar uma representação textual adequada.
        """
        result = TransportResult(
            success=True,
            message="OK",
            transport_id="transport-123",
        )

        text = repr(result)

        assert "TransportResult" in text
        assert "success=True" in text
        assert "transport-123" in text
