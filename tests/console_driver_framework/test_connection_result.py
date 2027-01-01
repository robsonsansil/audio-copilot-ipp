"""
Audio Copilot

I-110.5 — ConnectionResult

Testes unitários da classe ConnectionResult.

Nesta etapa (I-110.5), são verificados apenas a criação do objeto,
o armazenamento correto de seus atributos e sua representação
textual.

Nenhuma regra de negócio é implementada neste módulo.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.connection_result import (
    ConnectionResult,
)


class TestConnectionResult:
    """
    Testes da classe ConnectionResult.
    """

    def test_creates_success_result(self) -> None:
        """
        Deve criar um resultado de sucesso corretamente.
        """
        result = ConnectionResult(
            success=True,
            message="Connection initialized successfully.",
            connection_id="connection-001",
        )

        assert result.success is True
        assert (
            result.message
            == "Connection initialized successfully."
        )
        assert result.connection_id == "connection-001"

    def test_creates_failure_result(self) -> None:
        """
        Deve criar um resultado de falha corretamente.
        """
        result = ConnectionResult(
            success=False,
            message="Connection failed.",
            connection_id="connection-002",
        )

        assert result.success is False
        assert result.message == "Connection failed."
        assert result.connection_id == "connection-002"

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual correta.
        """
        result = ConnectionResult(
            success=True,
            message="OK",
            connection_id="abc-123",
        )

        assert (
            repr(result)
            == "ConnectionResult("
            "success=True, "
            "connection_id='abc-123')"
        )

