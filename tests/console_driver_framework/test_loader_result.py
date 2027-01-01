"""
Audio Copilot

I-110.4 — LoaderResult

Testes unitários da classe LoaderResult.

Nesta etapa (I-110.4), o LoaderResult representa apenas o resultado
de uma operação executada pelo Plugin Loader.

Nenhuma regra de negócio é implementada.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.loader_result import (
    LoaderResult,
)


class TestLoaderResult:
    """
    Testes da classe LoaderResult.
    """

    def test_creates_success_result(self) -> None:
        """
        Deve criar um resultado de sucesso corretamente.
        """
        result = LoaderResult(
            success=True,
            message="Loader initialized successfully.",
            loader_id="loader-001",
        )

        assert result.success is True
        assert (
            result.message
            == "Loader initialized successfully."
        )
        assert result.loader_id == "loader-001"

    def test_creates_failure_result(self) -> None:
        """
        Deve criar um resultado de falha corretamente.
        """
        result = LoaderResult(
            success=False,
            message="Initialization failed.",
            loader_id="loader-002",
        )

        assert result.success is False
        assert result.message == "Initialization failed."
        assert result.loader_id == "loader-002"

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual correta.
        """
        result = LoaderResult(
            success=True,
            message="OK",
            loader_id="loader-001",
        )

        expected = (
            "LoaderResult("
            "success=True, "
            "loader_id='loader-001')"
        )

        assert repr(result) == expected

