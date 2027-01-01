"""
Audio Copilot 

Grafo de
roteamento.
"""

from routing.route_connection import (
    RouteConnection,
)


class RoutingGraph:
    """
    Representa o grafo de
    roteamento do console.

    Cada conexão representa
    um caminho entre dois
    nós do sistema.

    Exemplos

    Canal 1
        ↓
    Main LR

    Canal 5
        ↓
    Aux 3

    Aux 3
        ↓
    Monitor Pastor
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa um
        grafo vazio.
        """

        self._connections: list[
            RouteConnection
        ] = []

    def add_connection(
        self,
        connection: RouteConnection,
    ) -> None:
        """
        Adiciona uma
        conexão ao
        grafo.
        """

        self._connections.append(
            connection,
        )

    def get_connections(
        self,
    ) -> list[
        RouteConnection
    ]:
        """
        Retorna todas as
        conexões do
        grafo.
        """

        return list(
            self._connections,
        )

    def count(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        conexões.
        """

        return len(
            self._connections,
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todas as
        conexões do
        grafo.
        """

        self._connections.clear()

    def is_empty(
        self,
    ) -> bool:
        """
        Informa se o
        grafo está vazio.
        """

        return (
            self.count()
            == 0
        )

