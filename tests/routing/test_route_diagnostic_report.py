"""
Audio Copilot 

Testes do
RouteDiagnosticReport.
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


def create_issue() -> RouteIssue:
    """
    Cria um problema
    padrão para os
    testes.
    """

    return RouteIssue(
        issue_type=(
            RouteIssueType.LOOP
        ),
        severity=(
            RouteSeverity.ERROR
        ),
        description=(
            "Loop detectado."
        ),
    )


def test_add_issue() -> None:
    """
    Deve adicionar um
    problema ao
    relatório.
    """

    report = (
        RouteDiagnosticReport()
    )

    report.add_issue(
        create_issue(),
    )

    assert (
        report.count()
        == 1
    )


def test_get_issues() -> None:
    """
    Deve retornar todos
    os problemas do
    relatório.
    """

    report = (
        RouteDiagnosticReport()
    )

    issue = (
        create_issue()
    )

    report.add_issue(
        issue,
    )

    issues = (
        report.get_issues()
    )

    assert (
        len(
            issues,
        )
        == 1
    )

    assert (
        issues[0]
        == issue
    )


def test_count() -> None:
    """
    Deve retornar a
    quantidade de
    problemas.
    """

    report = (
        RouteDiagnosticReport()
    )

    report.add_issue(
        create_issue(),
    )

    assert (
        report.count()
        == 1
    )


def test_clear() -> None:
    """
    Deve remover todos
    os problemas do
    relatório.
    """

    report = (
        RouteDiagnosticReport()
    )

    report.add_issue(
        create_issue(),
    )

    report.clear()

    assert (
        report.count()
        == 0
    )


def test_is_empty() -> None:
    """
    Deve informar
    quando o relatório
    estiver vazio.
    """

    report = (
        RouteDiagnosticReport()
    )

    assert (
        report.is_empty()
        is True
    )


def test_is_not_empty() -> None:
    """
    Deve informar
    quando o relatório
    possuir problemas.
    """

    report = (
        RouteDiagnosticReport()
    )

    report.add_issue(
        create_issue(),
    )

    assert (
        report.is_empty()
        is False
    )


def test_has_errors_false() -> None:
    """
    Deve informar que
    não existem
    problemas.
    """

    report = (
        RouteDiagnosticReport()
    )

    assert (
        report.has_errors()
        is False
    )


def test_has_errors_true() -> None:
    """
    Deve informar que
    existem problemas.
    """

    report = (
        RouteDiagnosticReport()
    )

    report.add_issue(
        create_issue(),
    )

    assert (
        report.has_errors()
        is True
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    report = (
        RouteDiagnosticReport()
    )

    assert isinstance(
        report,
        RouteDiagnosticReport,
    )


