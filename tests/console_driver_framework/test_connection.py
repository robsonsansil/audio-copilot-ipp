"""
Audio Copilot

I-110.5 — Connection

Testes unitários da classe Connection.

Nesta etapa (I-110.5), são verificados apenas a criação do objeto,
a geração automática do identificador único e sua representação
textual.

Nenhuma conexão real é estabelecida, nenhum protocolo é utilizado
e nenhuma comunicação com equipamentos externos é realizada.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.connection import (
    Connection,
)


class TestConnection:
    """
    Testes da classe Connection.
    """

    def test_creates_connection(self) -> None:
        """
        Deve criar uma Connection corretamente.
        """
        connection = Connection(
            host="192.168.0.100",
            port=80,
        )

        assert connection.host == "192.168.0.100"
        assert connection.port == 80
        assert isinstance(connection.id, str)
        assert len(connection.id) > 0

    def test_generates_unique_ids(self) -> None:
        """
        Deve gerar identificadores únicos.
        """
        connection1 = Connection(
            host="192.168.0.100",
            port=80,
        )

        connection2 = Connection(
            host="192.168.0.100",
            port=80,
        )

        assert connection1.id != connection2.id

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual correta.
        """
        connection = Connection(
            host="10.0.0.5",
            port=1234,
        )

        expected = (
            "Connection("
            f"id='{connection.id}', "
            "host='10.0.0.5', "
            "port=1234)"
        )

        assert repr(connection) == expected

