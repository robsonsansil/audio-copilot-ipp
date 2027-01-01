"""
Audio Copilot

I-110.3 — Testes do RegistryEntry

Testes unitários da classe RegistryEntry.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.registry_entry import RegistryEntry


class TestRegistryEntry:
    """
    Testes da classe RegistryEntry.
    """

    def test_creates_registry_entry(self) -> None:
        """
        Deve criar uma RegistryEntry corretamente.
        """
        entry = RegistryEntry(
            plugin_name="Ui Series Driver Plugin",
            plugin_version="1.0.0",
        )

        assert entry.plugin_name == "Ui Series Driver Plugin"
        assert entry.plugin_version == "1.0.0"
        assert isinstance(entry.id, str)
        assert len(entry.id) > 0

    def test_generates_unique_ids(self) -> None:
        """
        Deve gerar identificadores únicos para cada RegistryEntry.
        """
        entry1 = RegistryEntry(
            plugin_name="Plugin A",
            plugin_version="1.0.0",
        )

        entry2 = RegistryEntry(
            plugin_name="Plugin B",
            plugin_version="1.0.0",
        )

        assert entry1.id != entry2.id

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual correta.
        """
        entry = RegistryEntry(
            plugin_name="Ui Series Driver Plugin",
            plugin_version="1.0.0",
        )

        expected = (
            "RegistryEntry("
            f"id='{entry.id}', "
            "plugin_name='Ui Series Driver Plugin', "
            "plugin_version='1.0.0')"
        )

        assert repr(entry) == expected

