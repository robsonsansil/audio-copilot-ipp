"""
Audio Copilot

I-110.1 — FrameworkResult

Testes unitários do resultado produzido pelo Console Driver
Framework.

Nesta etapa (I-110.1), o FrameworkResult representa apenas o retorno
das operações executadas pelo Framework Core.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.framework_result import (
    FrameworkResult,
)


class TestFrameworkResult:
    """
    Testes da classe FrameworkResult.
    """

    def test_creates_success_result(self) -> None:
        """
        Deve criar corretamente um resultado de sucesso.
        """
        result = FrameworkResult(
            success=True,
            message="Framework initialized successfully.",
            framework_id="framework-001",
        )

        assert result.success is True
        assert (
            result.message
            == "Framework initialized successfully."
        )
        assert result.framework_id == "framework-001"

    def test_creates_failure_result(self) -> None:
        """
        Deve criar corretamente um resultado de falha.
        """
        result = FrameworkResult(
            success=False,
            message="Framework initialization failed.",
            framework_id="framework-001",
        )

        assert result.success is False
        assert (
            result.message
            == "Framework initialization failed."
        )
        assert result.framework_id == "framework-001"

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual esperada.
        """
        result = FrameworkResult(
            success=True,
            message="OK",
            framework_id="framework-001",
        )

        representation = repr(result)

        assert "FrameworkResult" in representation
        assert "success=True" in representation
        assert "framework-001" in representation


