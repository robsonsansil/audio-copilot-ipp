"""
Audio Copilot 

Conexão de
roteamento.
"""

from dataclasses import (
    dataclass,
)

from routing.route_node import (
    RouteNode,
)


@dataclass
class RouteConnection:
    """
    Representa uma conexão
    entre dois nós do grafo
    de roteamento.

    Uma conexão indica que
    o áudio pode fluir de um
    nó de origem para um
    nó de destino.

    Exemplos

    Canal 1
        ↓
    Main LR

    Aux 1
        ↓
    Monitor Pastor

    FX Return
        ↓
    Main LR

    As conexões são os
    elementos que unem os
    nós para formar o grafo
    completo de roteamento.
    """

    source: (
        RouteNode
    )

    destination: (
        RouteNode
    )

    enabled: bool = True

    def is_enabled(
        self,
    ) -> bool:
        """
        Informa se a
        conexão está
        habilitada.
        """

        return (
            self.enabled
        )

