"""
Audio Copilot

I-110.5 — ConnectionManager

Testes unitários do ConnectionManager.

Nesta etapa (I-110.5), o ConnectionManager é responsável apenas por
simular a inicialização de conexões em memória.

Nenhuma conexão TCP/IP, UDP, OSC, MIDI, USB, Serial ou qualquer
comunicação com equipamentos externos é realizada.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.connection import (
    Connection,
)
from src.console_driver_framework.connection_exception import (
    InvalidConnectionError,
)
from src.console_driver_framework.connection_manager import (
    ConnectionManager,
)
from src.console_driver_framework.connection_result import (
    ConnectionResult,
)


class TestConnectionManager:
    """
    Testes do ConnectionManager.
    """

    def test_initialize_returns_success_result(self) -> None:
        """
        Deve inicializar uma Connection com sucesso.
        """
        manager = ConnectionManager()

        connection = Connection(
            host="192.168.0.100",
            port=80,
        )

        result = manager.initialize(connection)

        assert isinstance(result, ConnectionResult)
        assert result.success is True
        assert (
            result.message
            == "Connection initialized successfully."
        )
        assert result.connection_id == connection.id

    def test_initialize_none_raises_invalid_connection_error(
        self,
    ) -> None:
        """
        Deve lançar InvalidConnectionError quando a Connection
        informada for None.
        """
        manager = ConnectionManager()

        with pytest.raises(InvalidConnectionError):
            manager.initialize(None)

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual correta.
        """
        manager = ConnectionManager()

        assert repr(manager) == "ConnectionManager()"

