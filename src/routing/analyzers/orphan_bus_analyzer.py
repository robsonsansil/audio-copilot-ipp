"""
Audio Copilot 

Analyzer de
barramentos
órfãos.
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
from routing.route_type import (
    RouteType,
)
from routing.routing_graph import (
    RoutingGraph,
)


class OrphanBusAnalyzer:
    """
    Detecta barramentos que
    recebem sinal mas não
    possuem nenhuma saída.

    Exemplo válido

    Canal
       ↓
    Aux
       ↓
    Main LR

    Exemplo órfão

    Canal
       ↓
    Aux
    """

    _BUS_TYPES = {
        RouteType.AUX,
        RouteType.MATRIX,
        RouteType.SUBGROUP,
        RouteType.FX,
    }

    def analyze(
        self,
        graph: RoutingGraph,
        report: RouteDiagnosticReport,
    ) -> None:
        """
        Analisa o grafo em
        busca de barramentos
        sem saída.
        """

        connections = (
            graph.get_connections()
        )

        for connection in connections:

            bus = (
                connection.destination
            )

            if bus is None:
                continue

            if (
                bus.route_type
                not in self._BUS_TYPES
            ):
                continue

            has_output = False

            for other in connections:

                if (
                    other.source
                    != bus
                ):
                    continue

                if (
                    other.destination
                    is None
                ):
                    continue

                has_output = True
                break

            if has_output:
                continue

            report.add_issue(
                RouteIssue(
                    issue_type=(
                        RouteIssueType.ORPHAN_BUS
                    ),
                    severity=(
                        RouteSeverity.WARNING
                    ),
                    description=(
                        "Barramento sem saída."
                    ),
                    route_name=(
                        bus.name
                    ),
                    recommendation=(
                        "Conecte este barramento "
                        "a um destino válido."
                    ),
                )
            )

