"""
Testes unitários para Discovery.

Audio Copilot

I-110.6 — Discovery

Valida a classe Discovery.

Nesta etapa (I-110.6), os testes verificam apenas:

- criação da entidade;
- geração automática de IDs;
- representação textual.

Nenhuma descoberta de consoles é realizada.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.discovery import Discovery


class TestDiscovery:
    """
    Testes da classe Discovery.
    """

    def test_creates_discovery(self) -> None:
        """
        Deve criar uma Discovery corretamente.
        """
        discovery = Discovery(
            network="192.168.1.0/24",
            protocol="UDP",
        )

        assert discovery.network == "192.168.1.0/24"
        assert discovery.protocol == "UDP"
        assert discovery.id is not None

    def test_generates_unique_ids(self) -> None:
        """
        Deve gerar IDs únicos.
        """
        first = Discovery(
            network="192.168.1.0/24",
            protocol="UDP",
        )

        second = Discovery(
            network="192.168.1.0/24",
            protocol="UDP",
        )

        assert first.id != second.id

    def test_repr(self) -> None:
        """
        Deve possuir representação textual válida.
        """
        discovery = Discovery(
            network="192.168.1.0/24",
            protocol="UDP",
        )

        representation = repr(discovery)

        assert "Discovery" in representation
        assert "192.168.1.0/24" in representation
        assert "UDP" in representation

