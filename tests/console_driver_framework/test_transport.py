"""
Testes unitários para Transport.

Audio Copilot

I-110.7 — Transport

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.transport import Transport


class TestTransport:
    """
    Testes da classe Transport.
    """

    def test_creates_transport(self) -> None:
        """
        Deve criar um Transport corretamente.
        """
        transport = Transport(
            protocol="TCP",
            description="TCP/IP transport",
        )

        assert transport.protocol == "TCP"
        assert transport.description == "TCP/IP transport"
        assert isinstance(transport.id, str)
        assert len(transport.id) > 0

    def test_generates_unique_ids(self) -> None:
        """
        Cada Transport deve possuir um ID único.
        """
        transport1 = Transport(
            protocol="TCP",
            description="Transport 1",
        )

        transport2 = Transport(
            protocol="UDP",
            description="Transport 2",
        )

        assert transport1.id != transport2.id

    def test_repr(self) -> None:
        """
        Deve gerar uma representação textual adequada.
        """
        transport = Transport(
            protocol="OSC",
            description="Open Sound Control",
        )

        text = repr(transport)

        assert "Transport" in text
        assert transport.id in text
        assert "OSC" in text
        assert "Open Sound Control" in text
