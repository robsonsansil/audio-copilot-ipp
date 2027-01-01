"""
Audio Copilot 

Motor de
diagnóstico de
roteamento.
"""

from routing.analyzers.consistency_analyzer import (
    ConsistencyAnalyzer,
)
from routing.analyzers.destination_analyzer import (
    DestinationAnalyzer,
)
from routing.analyzers.flow_analyzer import (
    FlowAnalyzer,
)
from routing.analyzers.loop_analyzer import (
    LoopAnalyzer,
)
from routing.analyzers.orphan_bus_analyzer import (
    OrphanBusAnalyzer,
)
from routing.route_diagnostic_report import (
    RouteDiagnosticReport,
)
from routing.routing_graph import (
    RoutingGraph,
)


class RouteDiagnosticEngine:
    """
    Executa todos os
    analisadores de
    roteamento.

    Cada analisador é
    responsável por uma
    categoria específica
    de validação.

    O resultado final é
    consolidado em um
    único relatório.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa os
        analisadores.
        """

        self._analyzers = [

            DestinationAnalyzer(),

            LoopAnalyzer(),

            OrphanBusAnalyzer(),

            FlowAnalyzer(),

            ConsistencyAnalyzer(),
        ]

    def analyze(
        self,
        graph: RoutingGraph,
    ) -> RouteDiagnosticReport:
        """
        Executa todos os
        analisadores sobre
        o grafo informado.
        """

        report = (
            RouteDiagnosticReport()
        )

        for analyzer in (
            self._analyzers
        ):
            analyzer.analyze(
                graph,
                report,
            )

        return report

    def get_analyzers(
        self,
    ) -> list:
        """
        Retorna todos os
        analisadores
        registrados.
        """

        return list(
            self._analyzers,
        )

    def analyzer_count(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        analisadores.
        """

        return len(
            self._analyzers,
        )

