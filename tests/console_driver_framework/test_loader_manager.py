"""
Audio Copilot

I-110.4 — LoaderManager

Testes unitários do LoaderManager.

Nesta etapa (I-110.4), o LoaderManager é responsável apenas por
simular a inicialização do Plugin Loader em memória.

Nenhum plugin é carregado dinamicamente, nenhuma console é
descoberta e nenhuma conexão externa é estabelecida.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.loader import Loader
from src.console_driver_framework.loader_exception import (
    InvalidLoaderError,
)
from src.console_driver_framework.loader_manager import (
    LoaderManager,
)
from src.console_driver_framework.loader_result import (
    LoaderResult,
)


class TestLoaderManager:
    """
    Testes do LoaderManager.
    """

    def test_initialize_returns_success_result(self) -> None:
        """
        Deve inicializar o Loader com sucesso.
        """
        manager = LoaderManager()

        loader = Loader(
            plugin_name="DummyPlugin",
            plugin_version="1.0.0",
        )

        result = manager.initialize(loader)

        assert isinstance(result, LoaderResult)
        assert result.success is True
        assert (
            result.message
            == "Loader initialized successfully."
        )
        assert result.loader_id == loader.id

    def test_initialize_none_raises_invalid_loader_error(
        self,
    ) -> None:
        """
        Deve lançar InvalidLoaderError quando o Loader
        informado for None.
        """
        manager = LoaderManager()

        with pytest.raises(InvalidLoaderError):
            manager.initialize(None)

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual correta.
        """
        manager = LoaderManager()

        assert repr(manager) == "LoaderManager()"

