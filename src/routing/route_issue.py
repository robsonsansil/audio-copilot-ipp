"""
Audio Copilot 

Problema de
roteamento.
"""

from dataclasses import (
    dataclass,
)

from routing.route_issue_type import (
    RouteIssueType,
)

from routing.route_severity import (
    RouteSeverity,
)


@dataclass
class RouteIssue:
    """
    Representa um problema
    encontrado durante a
    análise das rotas do
    console.

    Cada problema possui
    um tipo, um nível de
    severidade e uma
    descrição que poderá
    ser apresentada ao
    usuário.

    Exemplos

    - Canal sem destino

    - Barramento órfão

    - Loop de áudio

    - Fluxo interrompido

    - FX sem utilização
    """

    issue_type: (
        RouteIssueType
    )

    severity: (
        RouteSeverity
    )

    description: str

    route_name: (
        str | None
    ) = None

    recommendation: (
        str | None
    ) = None

    def is_critical(
        self,
    ) -> bool:
        """
        Informa se o
        problema possui
        severidade
        crítica.
        """

        return (
            self.severity
            == RouteSeverity.CRITICAL
        )

    def is_error(
        self,
    ) -> bool:
        """
        Informa se o
        problema possui
        severidade de
        erro.
        """

        return (
            self.severity
            == RouteSeverity.ERROR
        )

    def is_warning(
        self,
    ) -> bool:
        """
        Informa se o
        problema possui
        severidade de
        aviso.
        """

        return (
            self.severity
            == RouteSeverity.WARNING
        )

    def is_info(
        self,
    ) -> bool:
        """
        Informa se o
        problema possui
        severidade
        informativa.
        """

        return (
            self.severity
            == RouteSeverity.INFO
        )

