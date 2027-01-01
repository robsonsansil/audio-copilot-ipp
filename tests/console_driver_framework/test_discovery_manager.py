"""
Testes unitários para DiscoveryManager.

Audio Copilot

I-110.6 — DiscoveryManager

Valida a classe DiscoveryManager.

Nesta etapa (I-110.6), os testes verificam apenas:

- inicialização simulada de uma operação de Discovery;
- validação de entradas inexistentes;
- representação textual.

Nenhuma descoberta real de consoles digitais é realizada.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.discovery import Discovery
from src.console_driver_framework.discovery_exception import (
    InvalidDiscoveryError,
)
from src.console_driver_framework.discovery_manager import (
    DiscoveryManager,
)
from src.console_driver_framework.discovery_result import (
    DiscoveryResult,
)


class TestDiscoveryManager:
    """
    Testes da classe DiscoveryManager.
    """

    def test_initialize_returns_success_result(self) -> None:
        """
        Deve retornar DiscoveryResult ao inicializar uma operação de
        Discovery.
        """
        manager = DiscoveryManager()

        discovery = Discovery(
            network="192.168.1.0/24",
            protocol="UDP",
        )

        result = manager.initialize(discovery)

        assert isinstance(result, DiscoveryResult)
        assert result.success is True
        assert (
            result.message
            == "Discovery initialized successfully."
        )
        assert result.discovery_id == discovery.id

    def test_initialize_none_raises_invalid_discovery_error(
        self,
    ) -> None:
        """
        Deve lançar InvalidDiscoveryError quando a operação de
        Discovery for None.
        """
        manager = DiscoveryManager()

        with pytest.raises(InvalidDiscoveryError):
            manager.initialize(None)

    def test_repr(self) -> None:
        """
        Deve possuir representação textual válida.
        """
        manager = DiscoveryManager()

        assert repr(manager) == "DiscoveryManager()"

