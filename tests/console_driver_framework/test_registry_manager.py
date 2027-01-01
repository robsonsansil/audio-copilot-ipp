"""
Audio Copilot

I-110.3 — Testes do RegistryManager

Testes unitários do RegistryManager.

Nesta etapa (I-110.3), o RegistryManager é responsável apenas por
simular o registro de uma entrada do Plugin Registry em memória.

Nenhum plugin é carregado, nenhuma console é descoberta e nenhuma
conexão externa é estabelecida.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.registry_entry import (
    RegistryEntry,
)
from src.console_driver_framework.registry_exception import (
    InvalidRegistryEntryError,
)
from src.console_driver_framework.registry_manager import (
    RegistryManager,
)
from src.console_driver_framework.registry_result import (
    RegistryResult,
)


class TestRegistryManager:
    """
    Testes do RegistryManager.
    """

    def test_initialize_returns_success_result(self) -> None:
        """
        Deve inicializar uma RegistryEntry com sucesso.
        """
        manager = RegistryManager()

        entry = RegistryEntry(
            plugin_name="Ui Series Driver Plugin",
            plugin_version="1.0.0",
        )

        result = manager.initialize(entry)

        assert isinstance(result, RegistryResult)
        assert result.success is True
        assert (
            result.message
            == "Registry entry initialized successfully."
        )
        assert result.registry_id == entry.id

    def test_initialize_none_raises_invalid_registry_entry_error(
        self,
    ) -> None:
        """
        Deve lançar InvalidRegistryEntryError quando a entrada
        informada for None.
        """
        manager = RegistryManager()

        with pytest.raises(
            InvalidRegistryEntryError
        ):
            manager.initialize(None)

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual correta.
        """
        manager = RegistryManager()

        assert repr(manager) == "RegistryManager()"

