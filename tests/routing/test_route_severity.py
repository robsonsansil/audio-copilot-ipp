"""
Audio Copilot 

Testes do
RouteSeverity.
"""

from routing.route_severity import (
    RouteSeverity,
)


def test_info() -> None:
    """
    Deve possuir o
    valor INFO.
    """

    assert (
        RouteSeverity.INFO.value
        == "info"
    )


def test_warning() -> None:
    """
    Deve possuir o
    valor WARNING.
    """

    assert (
        RouteSeverity.WARNING.value
        == "warning"
    )


def test_error() -> None:
    """
    Deve possuir o
    valor ERROR.
    """

    assert (
        RouteSeverity.ERROR.value
        == "error"
    )


def test_critical() -> None:
    """
    Deve possuir o
    valor CRITICAL.
    """

    assert (
        RouteSeverity.CRITICAL.value
        == "critical"
    )


def test_total_values() -> None:
    """
    Deve possuir
    quatro níveis
    de severidade.
    """

    assert (
        len(
            RouteSeverity,
        )
        == 4
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    severity = (
        RouteSeverity.INFO
    )

    assert isinstance(
        severity,
        RouteSeverity,
    )


