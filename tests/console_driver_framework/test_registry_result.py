"""
Audio Copilot

I-110.3 — Testes do RegistryResult

Testes unitários da classe RegistryResult.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.registry_result import (
    RegistryResult,
)


class TestRegistryResult:
    """
    Testes da classe RegistryResult.
    """

    def test_creates_success_result(self) -> None:
        """
        Deve criar um RegistryResult de sucesso.
        """
        result = RegistryResult(
            success=True,
            message="Registry entry initialized successfully.",
            registry_id="registry-001",
        )

        assert result.success is True
        assert (
            result.message
            == "Registry entry initialized successfully."
        )
        assert result.registry_id == "registry-001"

    def test_creates_failure_result(self) -> None:
        """
        Deve criar um RegistryResult de falha.
        """
        result = RegistryResult(
            success=False,
            message="Registry initialization failed.",
            registry_id="registry-002",
        )

        assert result.success is False
        assert (
            result.message
            == "Registry initialization failed."
        )
        assert result.registry_id == "registry-002"

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual correta.
        """
        result = RegistryResult(
            success=True,
            message="Registry entry initialized successfully.",
            registry_id="registry-001",
        )

        expected = (
            "RegistryResult("
            "success=True, "
            "registry_id='registry-001')"
        )

        assert repr(result) == expected

