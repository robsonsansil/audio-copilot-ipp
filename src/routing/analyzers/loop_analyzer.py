"""
Audio Copilot 

Analyzer de
loops de
roteamento.
"""

from routing.route_diagnostic_report import (
    RouteDiagnosticReport,
)
from routing.route_issue import (
    RouteIssue,
)
from routing.route_issue_type import (
    RouteIssueType,
)
from routing.route_severity import (
    RouteSeverity,
)
from routing.routing_graph import (
    RoutingGraph,
)


class LoopAnalyzer:
    """
    Analisa o grafo em
    busca de loops de
    roteamento.

    Um loop ocorre quando
    uma conexão possui a
    mesma origem e destino.

    Exemplo:

    Aux 1
      ↓
    Aux 1

    Esta situação pode
    causar problemas de
    processamento e deve
    ser evitada.
    """

    def analyze(
        self,
        graph: RoutingGraph,
        report: RouteDiagnosticReport,
    ) -> None:
        """
        Analisa todas as
        conexões do grafo.
        """

        for connection in (
            graph.get_connections()
        ):

            if (
                connection.destination
                is None
            ):
                continue

            if (
                connection.source
                != connection.destination
            ):
                continue

            report.add_issue(
                RouteIssue(
                    issue_type=(
                        RouteIssueType.LOOP
                    ),
                    severity=(
                        RouteSeverity.CRITICAL
                    ),
                    description=(
                        "Loop de roteamento detectado."
                    ),
                    route_name=(
                        connection.source.name
                    ),
                    recommendation=(
                        "Remova a conexão que retorna ao próprio nó."
                    ),
                )
            )

