"""
Audio Copilot 

Testes do
RouteIssue.
"""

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
        route_name=(
            "Aux 1"
        ),
        recommendation=(
            "Remover conexão."
        ),
    )


def test_issue_type() -> None:
    """
    Deve armazenar
    corretamente o
    tipo do problema.
    """

    issue = (
        create_issue()
    )

    assert (
        issue.issue_type
        == RouteIssueType.LOOP
    )


def test_severity() -> None:
    """
    Deve armazenar
    corretamente a
    severidade.
    """

    issue = (
        create_issue()
    )

    assert (
        issue.severity
        == RouteSeverity.ERROR
    )


def test_description() -> None:
    """
    Deve armazenar
    corretamente a
    descrição.
    """

    issue = (
        create_issue()
    )

    assert (
        issue.description
        == "Loop detectado."
    )


def test_route_name() -> None:
    """
    Deve armazenar
    corretamente o
    nome da rota.
    """

    issue = (
        create_issue()
    )

    assert (
        issue.route_name
        == "Aux 1"
    )


def test_recommendation() -> None:
    """
    Deve armazenar
    corretamente a
    recomendação.
    """

    issue = (
        create_issue()
    )

    assert (
        issue.recommendation
        == "Remover conexão."
    )


def test_is_error() -> None:
    """
    Deve identificar
    severidade ERROR.
    """

    issue = (
        create_issue()
    )

    assert (
        issue.is_error()
        is True
    )


def test_is_warning() -> None:
    """
    Deve retornar
    False para
    WARNING.
    """

    issue = (
        create_issue()
    )

    assert (
        issue.is_warning()
        is False
    )


def test_is_info() -> None:
    """
    Deve retornar
    False para
    INFO.
    """

    issue = (
        create_issue()
    )

    assert (
        issue.is_info()
        is False
    )


def test_is_critical() -> None:
    """
    Deve retornar
    False para
    CRITICAL.
    """

    issue = (
        create_issue()
    )

    assert (
        issue.is_critical()
        is False
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    issue = (
        create_issue()
    )

    assert isinstance(
        issue,
        RouteIssue,
    )


