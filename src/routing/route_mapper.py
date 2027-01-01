"""
Audio Copilot 

Mapeador de
rotas.
"""

from routing.route import (
    Route,
)

from routing.route_node import (
    RouteNode,
)

from routing.route_repository import (
    RouteRepository,
)

from routing.route_type import (
    RouteType,
)


class RouteMapper:
    """
    Converte informações
    do console em um
    repositório de rotas.
    """

    def map(
        self,
        snapshot: dict |None,
    ) -> RouteRepository:
        """
        Converte um Snapshot
        em um RouteRepository.
        """

        repository = (
            RouteRepository()
        )

        if (
            snapshot is None
        ):
            return repository

        routes = (
            snapshot.get(
                "routes",
                [],
            )
        )

        for data in routes:

            repository.add(
                self.create(
                    data,
                )
            )

        return repository

    def create(
        self,
        data: dict,
    ) -> Route:
        """
        Cria uma Route
        a partir dos
        dados informados.
        """

        route = Route(
            enabled=data.get(
                "enabled",
                True,
            ),
        )

        source = data.get(
            "source",
        )

        if source:

            route.add_node(
                RouteNode(
                    name=source,
                    route_type=(
                        RouteType.AUX
                    ),
                )
            )

        destination = data.get(
            "destination",
        )

        if destination:

            route.add_node(
                RouteNode(
                    name=destination,
                    route_type=(
                        RouteType.MAIN_LR
                    ),
                )
            )

        return route

