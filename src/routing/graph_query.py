"""
Audio Copilot 

Consultas do
grafo.
"""

from routing.route_connection import (
    RouteConnection,
)

from routing.route_node import (
    RouteNode,
)

from routing.routing_graph import (
    RoutingGraph,
)


class GraphQuery:
    """
    Responsável por realizar
    consultas sobre um
    RoutingGraph.

    Esta classe concentra
    operações de pesquisa,
    evitando que o grafo
    acumule regras de
    consulta.
    """

    def __init__(
        self,
        graph: RoutingGraph,
    ) -> None:
        """
        Inicializa a consulta
        para um grafo.
        """

        self._graph = graph

    def get_connections(
        self,
    ) -> list[
        RouteConnection
    ]:
        """
        Retorna todas as
        conexões do grafo.
        """

        return (
            self._graph.get_connections()
        )

    def count_connections(
        self,
    ) -> int:
        """
        Retorna a quantidade
        de conexões.
        """

        return (
            self._graph.count()
        )

    def is_empty(
        self,
    ) -> bool:
        """
        Informa se o grafo
        está vazio.
        """

        return (
            self._graph.is_empty()
        )

    def find_by_source(
        self,
        source_name: str,
    ) -> list[
        RouteConnection
    ]:
        """
        Retorna todas as
        conexões cuja origem
        possua o nome
        informado.
        """

        return [
            connection
            for connection
            in self._graph.get_connections()
            if (
                connection.source.name
                == source_name
            )
        ]

    def find_by_destination(
        self,
        destination_name: str,
    ) -> list[
        RouteConnection
    ]:
        """
        Retorna todas as
        conexões cujo destino
        possua o nome
        informado.
        """

        return [
            connection
            for connection
            in self._graph.get_connections()
            if (
                connection.destination.name
                == destination_name
            )
        ]

    def get_sources(
        self,
    ) -> list[
        RouteNode
    ]:
        """
        Retorna todos os nós
        de origem.
        """

        return [
            connection.source
            for connection
            in self._graph.get_connections()
        ]

    def get_destinations(
        self,
    ) -> list[
        RouteNode
    ]:
        """
        Retorna todos os nós
        de destino.
        """

        return [
            connection.destination
            for connection
            in self._graph.get_connections()
        ]

