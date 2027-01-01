"""
Audio Copilot

I-110.4 — LoaderExecutor

Testes unitários do LoaderExecutor.

Nesta etapa (I-110.4), o LoaderExecutor apenas delega a operação
ao LoaderManager.

Nenhum plugin é carregado dinamicamente, nenhuma console é
descoberta e nenhuma conexão externa é estabelecida.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.loader import Loader
from src.console_driver_framework.loader_executor import (
    LoaderExecutor,
)
from src.console_driver_framework.loader_manager import (
    LoaderManager,
)
from src.console_driver_framework.loader_result import (
    LoaderResult,
)


class TestLoaderExecutor:
    """
    Testes do LoaderExecutor.
    """

    def test_execute_returns_success_result(self) -> None:
        """
        Deve retornar LoaderResult ao executar um Loader.
        """
        manager = LoaderManager()
        executor = LoaderExecutor(manager)

        loader = Loader(
            plugin_name="DummyPlugin",
            plugin_version="1.0.0",
        )

        result = executor.execute(loader)

        assert isinstance(result, LoaderResult)
        assert result.success is True
        assert (
            result.message
            == "Loader initialized successfully."
        )
        assert result.loader_id == loader.id

    def test_execute_uses_manager(self) -> None:
        """
        Deve utilizar o LoaderManager durante a execução.
        """
        manager = LoaderManager()
        executor = LoaderExecutor(manager)

        loader = Loader(
            plugin_name="DummyPlugin",
            plugin_version="1.0.0",
        )

        result = executor.execute(loader)

        assert result.loader_id == loader.id

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual correta.
        """
        manager = LoaderManager()
        executor = LoaderExecutor(manager)

        assert (
            repr(executor)
            == "LoaderExecutor(manager=LoaderManager)"
        )

