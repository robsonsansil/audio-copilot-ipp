"""
Audio Copilot

I-110.2 — Testes do PluginResult

Valida a estrutura do resultado produzido pelas operações dos
Console Driver Plugins.

Nesta etapa (I-110.2), os testes verificam apenas a criação do objeto,
o armazenamento de seus atributos e sua representação textual.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.plugin_result import (
    PluginResult,
)


class TestPluginResult:
    """
    Testes da classe PluginResult.
    """

    def test_creates_success_result(self) -> None:
        """
        Deve criar corretamente um resultado de sucesso.
        """
        result = PluginResult(
            success=True,
            message="Plugin validated successfully.",
            plugin_id="plugin-001",
        )

        assert result.success is True
        assert (
            result.message
            == "Plugin validated successfully."
        )
        assert result.plugin_id == "plugin-001"

    def test_creates_failure_result(self) -> None:
        """
        Deve criar corretamente um resultado de falha.
        """
        result = PluginResult(
            success=False,
            message="Plugin validation failed.",
            plugin_id="plugin-002",
        )

        assert result.success is False
        assert (
            result.message
            == "Plugin validation failed."
        )
        assert result.plugin_id == "plugin-002"

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual correta.
        """
        result = PluginResult(
            success=True,
            message="OK",
            plugin_id="plugin-123",
        )

        assert (
            repr(result)
            == "PluginResult(success=True, "
            "plugin_id='plugin-123')"
        )

