"""
Audio Copilot 

Analyzer de
destinos.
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


class DestinationAnalyzer:
    """
    Analisa o grafo em
    busca de conexões
    sem destino.

    Exemplo:

    Canal 1
        ↓
      (None)

    Neste caso a conexão
    é considerada inválida.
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
                is not None
            ):
                continue

            report.add_issue(
                RouteIssue(
                    issue_type=(
                        RouteIssueType.NO_DESTINATION
                    ),
                    severity=(
                        RouteSeverity.ERROR
                    ),
                    description=(
                        "Conexão sem destino."
                    ),
                    route_name=(
                        connection.source.name
                    ),
                    recommendation=(
                        "Conecte esta origem a um destino válido."
                    ),
                )
            )

