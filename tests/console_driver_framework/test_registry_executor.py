"""
Audio Copilot

I-110.3 — Testes do RegistryExecutor

Testes unitários do RegistryExecutor.

Nesta etapa (I-110.3), o RegistryExecutor apenas delega as operações
ao RegistryManager.

Nenhuma entrada é persistida, nenhum plugin é carregado, nenhuma
console é descoberta e nenhuma conexão externa é estabelecida.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.registry_entry import (
    RegistryEntry,
)
from src.console_driver_framework.registry_executor import (
    RegistryExecutor,
)
from src.console_driver_framework.registry_manager import (
    RegistryManager,
)
from src.console_driver_framework.registry_result import (
    RegistryResult,
)


class TestRegistryExecutor:
    """
    Testes do RegistryExecutor.
    """

    def test_execute_returns_success_result(self) -> None:
        """
        Deve retornar RegistryResult ao executar uma RegistryEntry.
        """
        manager = RegistryManager()
        executor = RegistryExecutor(manager)

        entry = RegistryEntry(
            plugin_name="Ui Series Driver Plugin",
            plugin_version="1.0.0",
        )

        result = executor.execute(entry)

        assert isinstance(result, RegistryResult)
        assert result.success is True
        assert (
            result.message
            == "Registry entry initialized successfully."
        )
        assert result.registry_id == entry.id

    def test_execute_uses_manager(self) -> None:
        """
        Deve utilizar o RegistryManager durante a execução.
        """
        manager = RegistryManager()
        executor = RegistryExecutor(manager)

        entry = RegistryEntry(
            plugin_name="Ui Series Driver Plugin",
            plugin_version="1.0.0",
        )

        result = executor.execute(entry)

        assert result.success is True

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual correta.
        """
        manager = RegistryManager()
        executor = RegistryExecutor(manager)

        assert (
            repr(executor)
            == "RegistryExecutor(manager=RegistryManager)"
        )

