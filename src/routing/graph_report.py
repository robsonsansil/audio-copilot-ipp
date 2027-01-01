"""
Audio Copilot 

Relatório do
grafo de áudio.
"""

from routing.routing_graph import (
    RoutingGraph,
)


class GraphReport:
    """
    Gera informações
    resumidas sobre
    um RoutingGraph.
    """

    def __init__(
        self,
        graph: RoutingGraph,
    ) -> None:
        """
        Inicializa o
        relatório.
        """

        self._graph = graph

    def total_connections(
        self,
    ) -> int:
        """
        Retorna a quantidade
        total de conexões.
        """

        return (
            self._graph.count()
        )

    def is_empty(
        self,
    ) -> bool:
        """
        Informa se o
        grafo está vazio.
        """

        return (
            self._graph.is_empty()
        )

    def summary(
        self,
    ) -> dict:
        """
        Retorna um resumo
        do grafo.
        """

        return {
            "connections": (
                self.total_connections()
            ),
            "empty": (
                self.is_empty()
            ),
        }

