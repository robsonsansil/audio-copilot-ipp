"""
Testes unitários para TransportManager.

Audio Copilot

I-110.7 — TransportManager

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.transport import Transport
from src.console_driver_framework.transport_exception import (
    InvalidTransportError,
)
from src.console_driver_framework.transport_manager import (
    TransportManager,
)
from src.console_driver_framework.transport_result import (
    TransportResult,
)


class TestTransportManager:
    """
    Testes da classe TransportManager.
    """

    def test_initialize_returns_success_result(self) -> None:
        """
        Deve retornar um TransportResult indicando sucesso.
        """
        manager = TransportManager()

        transport = Transport(
            protocol="TCP",
            description="TCP/IP transport",
        )

        result = manager.initialize(transport)

        assert isinstance(result, TransportResult)
        assert result.success is True
        assert (
            result.message
            == "Transport initialized successfully."
        )
        assert result.transport_id == transport.id

    def test_initialize_none_raises_invalid_transport_error(
        self,
    ) -> None:
        """
        Deve lançar InvalidTransportError quando o
        Transport for None.
        """
        manager = TransportManager()

        with pytest.raises(InvalidTransportError):
            manager.initialize(None)

    def test_repr(self) -> None:
        """
        Deve gerar uma representação textual adequada.
        """
        manager = TransportManager()

        assert repr(manager) == "TransportManager()"
