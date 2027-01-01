"""
Testes unitários para DiscoveryExecutor.

Audio Copilot

I-110.6 — DiscoveryExecutor

Valida a classe DiscoveryExecutor.

Nesta etapa (I-110.6), os testes verificam apenas:

- delegação da execução ao DiscoveryManager;
- retorno do DiscoveryResult;
- representação textual.

Nenhuma descoberta real de consoles digitais é realizada.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.discovery import Discovery
from src.console_driver_framework.discovery_executor import (
    DiscoveryExecutor,
)
from src.console_driver_framework.discovery_manager import (
    DiscoveryManager,
)
from src.console_driver_framework.discovery_result import (
    DiscoveryResult,
)


class TestDiscoveryExecutor:
    """
    Testes da classe DiscoveryExecutor.
    """

    def test_execute_returns_success_result(self) -> None:
        """
        Deve retornar DiscoveryResult ao executar uma operação de
        Discovery.
        """
        manager = DiscoveryManager()
        executor = DiscoveryExecutor(manager)

        discovery = Discovery(
            network="192.168.1.0/24",
            protocol="UDP",
        )

        result = executor.execute(discovery)

        assert isinstance(result, DiscoveryResult)
        assert result.success is True
        assert (
            result.message
            == "Discovery initialized successfully."
        )
        assert result.discovery_id == discovery.id

    def test_execute_uses_manager(self) -> None:
        """
        Deve utilizar o DiscoveryManager durante a execução.
        """
        manager = DiscoveryManager()
        executor = DiscoveryExecutor(manager)

        discovery = Discovery(
            network="10.0.0.0/24",
            protocol="mDNS",
        )

        result = executor.execute(discovery)

        assert result.success is True
        assert result.discovery_id == discovery.id

    def test_repr(self) -> None:
        """
        Deve possuir representação textual válida.
        """
        manager = DiscoveryManager()
        executor = DiscoveryExecutor(manager)

        assert (
            repr(executor)
            == "DiscoveryExecutor(manager=DiscoveryManager)"
        )

