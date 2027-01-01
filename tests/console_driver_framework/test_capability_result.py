"""
Testes unitários do módulo capability_result.py.

Audio Copilot

I-110.8 — CapabilityResult

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.capability_result import (
    CapabilityResult,
)


class TestCapabilityResult:
    """
    Testes da classe CapabilityResult.
    """

    def test_creates_success_result(self) -> None:
        """
        Deve criar um resultado de sucesso corretamente.
        """
        result = CapabilityResult(
            success=True,
            message="Capability initialized successfully.",
            capability_id="capability-001",
        )

        assert result.success is True
        assert (
            result.message
            == "Capability initialized successfully."
        )
        assert result.capability_id == "capability-001"

    def test_creates_failure_result(self) -> None:
        """
        Deve criar um resultado de falha corretamente.
        """
        result = CapabilityResult(
            success=False,
            message="Capability initialization failed.",
            capability_id="capability-002",
        )

        assert result.success is False
        assert (
            result.message
            == "Capability initialization failed."
        )
        assert result.capability_id == "capability-002"

    def test_repr(self) -> None:
        """
        Deve retornar uma representação textual válida.
        """
        result = CapabilityResult(
            success=True,
            message="OK",
            capability_id="capability-123",
        )

        representation = repr(result)

        assert "CapabilityResult" in representation
        assert "success=True" in representation
        assert "capability-123" in representation
