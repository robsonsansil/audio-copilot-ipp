"""
Testes unitários para TransportExecutor.

Audio Copilot

I-110.7 — TransportExecutor

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.transport import Transport
from src.console_driver_framework.transport_executor import (
    TransportExecutor,
)
from src.console_driver_framework.transport_manager import (
    TransportManager,
)
from src.console_driver_framework.transport_result import (
    TransportResult,
)


class TestTransportExecutor:
    """
    Testes da classe TransportExecutor.
    """

    def test_execute_returns_success_result(self) -> None:
        """
        Deve retornar um TransportResult indicando sucesso.
        """
        manager = TransportManager()
        executor = TransportExecutor(manager)

        transport = Transport(
            protocol="TCP",
            description="TCP/IP transport",
        )

        result = executor.execute(transport)

        assert isinstance(result, TransportResult)
        assert result.success is True
        assert (
            result.message
            == "Transport initialized successfully."
        )
        assert result.transport_id == transport.id

    def test_execute_uses_manager(self) -> None:
        """
        Deve utilizar o TransportManager para executar
        a operação.
        """
        manager = TransportManager()
        executor = TransportExecutor(manager)

        transport = Transport(
            protocol="OSC",
            description="Open Sound Control",
        )

        result = executor.execute(transport)

        assert result.transport_id == transport.id

    def test_repr(self) -> None:
        """
        Deve gerar uma representação textual adequada.
        """
        manager = TransportManager()
        executor = TransportExecutor(manager)

        assert (
            repr(executor)
            == "TransportExecutor(manager=TransportManager)"
        )
