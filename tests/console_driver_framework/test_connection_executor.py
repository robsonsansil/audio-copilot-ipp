"""
Audio Copilot

I-110.5 — ConnectionExecutor

Testes unitários do ConnectionExecutor.

Nesta etapa (I-110.5), o ConnectionExecutor apenas delega a
inicialização da Connection ao ConnectionManager.

Nenhuma conexão real é estabelecida, nenhum protocolo é utilizado
e nenhuma comunicação com equipamentos externos é realizada.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.connection import (
    Connection,
)
from src.console_driver_framework.connection_executor import (
    ConnectionExecutor,
)
from src.console_driver_framework.connection_manager import (
    ConnectionManager,
)
from src.console_driver_framework.connection_result import (
    ConnectionResult,
)


class TestConnectionExecutor:
    """
    Testes do ConnectionExecutor.
    """

    def test_execute_returns_success_result(self) -> None:
        """
        Deve retornar ConnectionResult ao executar uma Connection.
        """
        manager = ConnectionManager()
        executor = ConnectionExecutor(manager)

        connection = Connection(
            host="192.168.0.100",
            port=80,
        )

        result = executor.execute(connection)

        assert isinstance(result, ConnectionResult)
        assert result.success is True
        assert (
            result.message
            == "Connection initialized successfully."
        )
        assert result.connection_id == connection.id

    def test_execute_uses_manager(self) -> None:
        """
        Deve utilizar o ConnectionManager durante a execução.
        """
        manager = ConnectionManager()
        executor = ConnectionExecutor(manager)

        connection = Connection(
            host="10.0.0.5",
            port=5000,
        )

        result = executor.execute(connection)

        assert result.connection_id == connection.id

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual correta.
        """
        manager = ConnectionManager()
        executor = ConnectionExecutor(manager)

        assert (
            repr(executor)
            == "ConnectionExecutor("
            "manager=ConnectionManager)"
        )

