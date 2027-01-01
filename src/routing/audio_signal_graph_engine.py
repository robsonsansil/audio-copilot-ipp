"""
Audio Copilot 

Motor de
grafo de sinal.
"""

from routing.route_connection import (
    RouteConnection,
)

from routing.route_repository import (
    RouteRepository,
)

from routing.routing_graph import (
    RoutingGraph,
)


class AudioSignalGraphEngine:
    """
    Responsável por construir
    o grafo de sinal a partir
    das rotas existentes.

    Nesta Sprint apenas realiza
    a transformação do
    RouteRepository em um
    RoutingGraph.

    Nas próximas Sprints serão
    adicionados algoritmos de
    navegação, busca e análise
    do fluxo de áudio.
    """

    def build(
        self,
        repository: RouteRepository,
    ) -> RoutingGraph:
        """
        Constrói um grafo de
        roteamento a partir do
        repositório de rotas.
        """

        graph = (
            RoutingGraph()
        )

        for route in (
            repository.get_all()
        ):

            source = (
                route.source
            )

            destination = (
                route.destination
            )

            if (
                source is None
                or destination is None
            ):
                continue

            graph.add_connection(
                RouteConnection(
                    source=source,
                    destination=destination,
                    enabled=(
                        route.enabled
                    ),
                )
            )

        return graph

