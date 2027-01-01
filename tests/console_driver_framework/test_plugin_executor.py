"""
Audio Copilot

I-110.2 — PluginExecutor

Testes unitários do PluginExecutor.

Nesta etapa (I-110.2), o PluginExecutor apenas delega a inicialização
do Plugin Contract ao PluginManager.

Nenhum plugin é carregado dinamicamente, nenhuma console é descoberta
e nenhuma conexão externa é estabelecida.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.plugin_contract import (
    PluginContract,
)
from src.console_driver_framework.plugin_executor import (
    PluginExecutor,
)
from src.console_driver_framework.plugin_manager import (
    PluginManager,
)
from src.console_driver_framework.plugin_result import (
    PluginResult,
)


class DummyPlugin(PluginContract):
    """
    Implementação mínima do PluginContract utilizada nos testes.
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


class TestPluginExecutor:
    """
    Testes do PluginExecutor.
    """

    def test_execute_returns_success_result(self) -> None:
        """
        Deve retornar PluginResult ao executar um plugin.
        """
        manager = PluginManager()
        executor = PluginExecutor(manager)

        plugin = DummyPlugin()

        result = executor.execute(plugin)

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

    def test_execute_uses_manager(self) -> None:
        """
        Deve utilizar o PluginManager durante a execução.
        """
        manager = PluginManager()
        executor = PluginExecutor(manager)

        plugin = DummyPlugin()

        result = executor.execute(plugin)

        assert result.success is True

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual correta.
        """
        manager = PluginManager()
        executor = PluginExecutor(manager)

        assert (
            repr(executor)
            == "PluginExecutor(manager=PluginManager)"
        )

