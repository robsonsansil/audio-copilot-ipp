"""
Testes unitários para DiscoveryResult.

Audio Copilot

I-110.6 — DiscoveryResult

Valida a classe DiscoveryResult.

Nesta etapa (I-110.6), os testes verificam apenas:

- criação do resultado com sucesso;
- criação do resultado com falha;
- representação textual.

Nenhuma regra de negócio é executada.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.discovery_result import (
    DiscoveryResult,
)


class TestDiscoveryResult:
    """
    Testes da classe DiscoveryResult.
    """

    def test_creates_success_result(self) -> None:
        """
        Deve criar um resultado de sucesso.
        """
        result = DiscoveryResult(
            success=True,
            message="Discovery initialized successfully.",
            discovery_id="discovery-001",
        )

        assert result.success is True
        assert (
            result.message
            == "Discovery initialized successfully."
        )
        assert result.discovery_id == "discovery-001"

    def test_creates_failure_result(self) -> None:
        """
        Deve criar um resultado de falha.
        """
        result = DiscoveryResult(
            success=False,
            message="Discovery initialization failed.",
            discovery_id="discovery-001",
        )

        assert result.success is False
        assert (
            result.message
            == "Discovery initialization failed."
        )
        assert result.discovery_id == "discovery-001"

    def test_repr(self) -> None:
        """
        Deve possuir representação textual válida.
        """
        result = DiscoveryResult(
            success=True,
            message="OK",
            discovery_id="abc123",
        )

        representation = repr(result)

        assert "DiscoveryResult" in representation
        assert "success=True" in representation
        assert "abc123" in representation

