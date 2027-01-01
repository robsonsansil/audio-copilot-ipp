"""
Audio Copilot 

Relatório de
diagnóstico
de rotas.
"""

from dataclasses import (
    dataclass,
    field,
)

from routing.route_issue import (
    RouteIssue,
)


@dataclass
class RouteDiagnosticReport:
    """
    Representa o resultado
    completo da análise
    das rotas do console.

    O relatório reúne todos
    os problemas encontrados
    durante a execução dos
    analisadores de rotas.

    Posteriormente este
    relatório será utilizado
    pela IA para gerar
    recomendações,
    priorizações e ações
    automáticas.
    """

    issues: list[
        RouteIssue
    ] = field(
        default_factory=list,
    )

    def add_issue(
        self,
        issue: RouteIssue,
    ) -> None:
        """
        Adiciona um
        problema ao
        relatório.
        """

        self.issues.append(
            issue,
        )

    def get_issues(
        self,
    ) -> list[
        RouteIssue
    ]:
        """
        Retorna todos os
        problemas do
        relatório.
        """

        return list(
            self.issues,
        )

    def count(
        self,
    ) -> int:
        """
        Retorna a quantidade
        de problemas
        encontrados.
        """

        return len(
            self.issues,
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todos os
        problemas do
        relatório.
        """

        self.issues.clear()

    def is_empty(
        self,
    ) -> bool:
        """
        Informa se o
        relatório está
        vazio.
        """

        return (
            self.count()
            == 0
        )

    def has_errors(
        self,
    ) -> bool:
        """
        Informa se existe
        pelo menos um
        problema registrado.
        """

        return (
            self.count()
            > 0
        )

