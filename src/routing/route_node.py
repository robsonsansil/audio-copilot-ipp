"""
Audio Copilot 

Nó de
roteamento.
"""

from dataclasses import (
    dataclass,
)

from routing.route_type import (
    RouteType,
)


@dataclass(
    slots=True,
    frozen=True,
)
class RouteNode:
    """
    Representa um nó do
    grafo de roteamento.

    Um nó representa qualquer
    elemento por onde o áudio
    pode passar durante seu
    percurso.

    Exemplos:

    - Canal
    - Main LR
    - Auxiliar
    - Matrix
    - FX
    - USB
    - Broadcast
    - Recording
    - Headphone
    - Hardware Output
    - Processador
    - Caixa acústica

    Todos os caminhos de
    áudio são construídos a
    partir destes nós.
    """

    name: str

    route_type: (
        RouteType
    )

    enabled: bool = True

    def is_enabled(
        self,
    ) -> bool:
        """
        Informa se o nó
        está habilitado.
        """

        return (
            self.enabled
        )

