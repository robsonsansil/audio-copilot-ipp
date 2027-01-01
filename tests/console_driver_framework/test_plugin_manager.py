"""
Audio Copilot

I-110.2 — PluginManager

Testes unitários do PluginManager.

Nesta etapa (I-110.2), o PluginManager é responsável apenas por
simular a inicialização de um Console Driver Plugin em memória.

Nenhum plugin é carregado dinamicamente, nenhuma console é descoberta
e nenhuma conexão externa é estabelecida.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.plugin_contract import (
    PluginContract,
)
from src.console_driver_framework.plugin_exception import (
    InvalidPluginError,
)
from src.console_driver_framework.plugin_manager import (
    PluginManager,
)
from src.console_driver_framework.plugin_result import (
    PluginResult,
)


class DummyPlugin(PluginContract):
    """
    Implementação mínima do contrato utilizada nos testes.
    """

    def connect(self) -> None:
        pass

    def disconnect(self) -> None:
        pass

    def execute(self, command: str) -> None:
        pass

    def capabilities(self) -> dict[str, bool]:
        return {}

    def information(self) -> dict[str, str]:
        return {}

    def health(self) -> bool:
        return True


class TestPluginManager:
    """
    Testes do PluginManager.
    """

    def test_initialize_returns_success_result(self) -> None:
        """
        Deve inicializar um plugin com sucesso.
        """
        manager = PluginManager()

        plugin = DummyPlugin()

        result = manager.initialize(plugin)

        assert isinstance(result, PluginResult)
        assert result.success is True
        assert (
            result.message
            == "Plugin initialized successfully."
        )
        assert (
            result.plugin_id
            == plugin.__class__.__name__
        )

    def test_initialize_none_raises_invalid_plugin_error(
        self,
    ) -> None:
        """
        Deve lançar InvalidPluginError quando o plugin
        informado for None.
        """
        manager = PluginManager()

        with pytest.raises(InvalidPluginError):
            manager.initialize(None)

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual correta.
        """
        manager = PluginManager()

        assert repr(manager) == "PluginManager()"

