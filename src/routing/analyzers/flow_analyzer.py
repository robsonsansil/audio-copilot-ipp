"""
Audio Copilot 

Flow Analyzer

Analisa se existem
quebras no fluxo de
áudio do grafo.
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


class FlowAnalyzer:
    """
    Verifica se existem
    conexões com fluxo
    interrompido.

    Atualmente considera
    inválida qualquer
    conexão cujo destino
    seja None.

    Futuramente este
    analisador também irá
    verificar:

    • caminhos incompletos

    • nós inacessíveis

    • interrupções entre
      barramentos

    • rotas mortas
    """

    def analyze(
        self,
        graph: RoutingGraph,
        report: RouteDiagnosticReport,
    ) -> None:
        """
        Analisa todo o
        grafo.
        """

        for connection in (
            graph.get_connections()
        ):

            if (
                connection.destination
                is None
            ):
                report.add_issue(
                    RouteIssue(
                        issue_type=(
                            RouteIssueType.FLOW_BREAK
                        ),
                        severity=(
                            RouteSeverity.ERROR
                        ),
                        description=(
                            "Fluxo de áudio interrompido."
                        ),
                        route_name=(
                            connection.source.name
                        ),
                        recommendation=(
                            "Conecte um destino válido."
                        ),
                    )
                )

