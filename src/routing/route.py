"""
Audio Copilot 

Rota de
ï¿½udio.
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
    pelo ï¿½udio.

    Uma rota ï¿½ composta por
    uma sequï¿½ncia ordenada
    de nï¿½s, iniciando na
    origem e terminando no
    destino.

    Exemplos

    Microfone

        ?

    Prï¿½

        ?

    HPF

        ?

    EQ

        ?

    Compressor

        ?

    Main LR

        ?

    PA

    Outro exemplo

    Canal

        ?

    Aux 3

        ?

    Monitor Vocal

    As rotas permitem ao
    sistema compreender
    todo o fluxo de ï¿½udio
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
        Adiciona um nï¿½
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
        nï¿½s da rota.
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
        de nï¿½s.
        """

        return len(
            self.nodes,
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todos
        os nï¿½s da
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
        Retorna o nï¿½ de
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
        Retorna o nï¿½ de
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
        Retorna o nï¿½ de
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
        Retorna o nï¿½ de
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
        rota estï¿½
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
        rota estï¿½
        habilitada.
        """

        return (
            self.enabled
        )

