"""
Audio Copilot IPP

Rota de
Ã¡udio.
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
    pelo Ã¡udio.

    Uma rota Ã© composta por
    uma sequÃªncia ordenada
    de nÃ³s, iniciando na
    origem e terminando no
    destino.

    Exemplos

    Microfone

        â†“

    PrÃ©

        â†“

    HPF

        â†“

    EQ

        â†“

    Compressor

        â†“

    Main LR

        â†“

    PA

    Outro exemplo

    Canal

        â†“

    Aux 3

        â†“

    Monitor Vocal

    As rotas permitem ao
    sistema compreender
    todo o fluxo de Ã¡udio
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
        Adiciona um nÃ³
        ao final da rota.
        """

        self.nodes.append(
            node,
        )

    def get_source(
        self,
    ) -> (
        RouteNode
        | None
    ):
        """
        Retorna o nÃ³ de
        origem da rota.
        """

        if not self.nodes:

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
        Retorna o nÃ³ de
        destino da rota.
        """

        if not self.nodes:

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
        rota estÃ¡ vazia.
        """

        return (
            len(
                self.nodes,
            )
            == 0
        )

    def is_enabled(
        self,
    ) -> bool:
        """
        Informa se a
        rota estÃ¡
        habilitada.
        """

        return (
            self.enabled
        )
