"""
Audio Copilot 

Analisador de
consistência.
"""

from routing.route_connection import (
    RouteConnection,
)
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


class ConsistencyAnalyzer:
    """
    Analisa inconsistências
    básicas do grafo de
    roteamento.

    Nesta primeira versão,
    verifica apenas conexões
    desabilitadas.

    Futuramente poderá
    detectar:

    - incompatibilidade de tipos
    - nós inexistentes
    - duplicidades
    - conflitos
    - inconsistências de clock
    """

    def analyze(
        self,
        graph: RoutingGraph,
        report: RouteDiagnosticReport,
    ) -> None:
        """
        Executa a análise de
        consistência.
        """

        for connection in (
            graph.get_connections()
        ):
            self._analyze_connection(
                connection,
                report,
            )

    def _analyze_connection(
        self,
        connection: RouteConnection,
        report: RouteDiagnosticReport,
    ) -> None:
        """
        Analisa uma única
        conexão.
        """

        if (
            not connection.enabled
        ):
            report.add_issue(
                RouteIssue(
                    issue_type=(
                        RouteIssueType.INCONSISTENCY
                    ),
                    severity=(
                        RouteSeverity.WARNING
                    ),
                    description=(
                        "Conexão desabilitada."
                    ),
                    route_name=(
                        f"{connection.source.name}"
                        " -> "
                        f"{connection.destination.name}"
                    ),
                    recommendation=(
                        "Verifique se esta "
                        "conexão deveria "
                        "estar ativa."
                    ),
                )
            )

