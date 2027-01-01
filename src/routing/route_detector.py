"""
Audio Copilot 

Detector de
rotas.
"""

from routing.route_mapper import (
    RouteMapper,
)

from routing.route_repository import (
    RouteRepository,
)


class RouteDetector:
    """
    Responsável por detectar
    as rotas existentes em um
    Snapshot do console.

    Nesta Sprint a detecção
    utiliza o RouteMapper.

    Nas próximas Sprints a
    leitura será realizada
    automaticamente a partir
    do console.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa o
        detector.
        """

        self._mapper = (
            RouteMapper()
        )

    def detect(
        self,
        snapshot: dict
        | None,
    ) -> RouteRepository:
        """
        Detecta as rotas
        existentes no
        Snapshot.
        """

        return (
            self._mapper.map(
                snapshot,
            )
        )

