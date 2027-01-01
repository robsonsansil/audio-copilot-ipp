"""
Audio Copilot 

Repositório de
rotas de áudio.
"""

from routing.route import (
    Route,
)


class RouteRepository:
    """
    Armazena todas as
    rotas conhecidas pelo
    sistema.

    Cada rota representa
    um caminho completo
    do sinal de áudio.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa o
        repositório.
        """

        self._routes: list[
            Route
        ] = []

    def add(
        self,
        route: Route,
    ) -> None:
        """
        Adiciona uma
        rota ao
        repositório.
        """

        self._routes.append(
            route,
        )

    def get_all(
        self,
    ) -> list[
        Route
    ]:
        """
        Retorna todas as
        rotas conhecidas.
        """

        return list(
            self._routes,
        )

    def get_by_name(
        self,
        name: str,
    ) -> (
        Route
        | None
    ):
        """
        Localiza uma rota
        pelo nome.
        """

        for route in (
            self._routes
        ):

            if (
                route.name.lower()
                == name.lower()
            ):

                return route

        return None

    def remove(
        self,
        route: Route,
    ) -> None:
        """
        Remove uma
        rota do
        repositório.
        """

        self._routes.remove(
            route,
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todas as
        rotas.
        """

        self._routes.clear()

    def count(
        self,
    ) -> int:
        """
        Retorna a quantidade
        de rotas.
        """

        return len(
            self._routes,
        )

    def is_empty(
        self,
    ) -> bool:
        """
        Informa se o
        repositório está
        vazio.
        """

        return (
            self.count()
            == 0
        )

