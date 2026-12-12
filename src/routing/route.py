"""
Audio Copilot 

Rota de
áudio.
"""

from dataclasses import (
    dataclass,
    field,
)

from routing.route_node import (
    RouteNode,
)


@dataclass
class Route:
    """
    Representa um caminho
    completo percorrido
    pelo áudio.

    Uma rota é composta por
    uma sequência ordenada
    de nós, iniciando na
    origem e terminando no
    destino.

    Exemplos

    Microfone

        ↓

    Pré

        ↓

    HPF

        ↓

    EQ

        ↓

    Compressor

        ↓

    Main LR

        ↓

    PA

    Outro exemplo

    Canal

        ↓

    Aux 3

        ↓

    Monitor Vocal

    As rotas permitem ao
    sistema compreender
    todo o fluxo de áudio
    existente no console.
    """

    nodes: list[
        RouteNode
    ] = field(
        default_factory=list,
    )

    enabled: bool = True

    def add_node(
        self,
        node: RouteNode,
    ) -> None:
        """
        Adiciona um nó
        ao final da rota.
        """

        self.nodes.append(
            node,
        )

    def get_nodes(
        self,
    ) -> list[
        RouteNode
    ]:
        """
        Retorna todos os
        nós da rota.
        """

        return list(
            self.nodes,
        )

    def count(
        self,
    ) -> int:
        """
        Retorna a
        quantidade
        de nós.
        """

        return len(
            self.nodes,
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todos
        os nós da
        rota.
        """

        self.nodes.clear()

    def get_source(
        self,
    ) -> (
        RouteNode
        | None
    ):
        """
        Retorna o nó de
        origem da rota.
        """

        if self.is_empty():

            return None

        return self.nodes[0]

    @property
    def source(
        self,
    ) -> (
        RouteNode
        | None
    ):
        """
        Retorna o nó de
        origem da rota.
        """

        return (
            self.get_source()
        )

    def get_destination(
        self,
    ) -> (
        RouteNode
        | None
    ):
        """
        Retorna o nó de
        destino da rota.
        """

        if self.is_empty():

            return None

        return self.nodes[-1]

    @property
    def destination(
        self,
    ) -> (
        RouteNode
        | None
    ):
        """
        Retorna o nó de
        destino da rota.
        """

        return (
            self.get_destination()
        )

    def is_empty(
        self,
    ) -> bool:
        """
        Informa se a
        rota está
        vazia.
        """

        return (
            self.count()
            == 0
        )

    def is_enabled(
        self,
    ) -> bool:
        """
        Informa se a
        rota está
        habilitada.
        """

        return (
            self.enabled
        )