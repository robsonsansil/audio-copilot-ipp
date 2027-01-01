"""
Audio Copilot 

Testes do
RouteIssueType.
"""

from routing.route_issue_type import (
    RouteIssueType,
)


def test_no_destination() -> None:
    """
    Deve possuir o
    valor NO_DESTINATION.
    """

    assert (
        RouteIssueType.NO_DESTINATION.value
        == "no_destination"
    )


def test_orphan_bus() -> None:
    """
    Deve possuir o
    valor ORPHAN_BUS.
    """

    assert (
        RouteIssueType.ORPHAN_BUS.value
        == "orphan_bus"
    )


def test_unused_fx() -> None:
    """
    Deve possuir o
    valor UNUSED_FX.
    """

    assert (
        RouteIssueType.UNUSED_FX.value
        == "unused_fx"
    )


def test_loop() -> None:
    """
    Deve possuir o
    valor LOOP.
    """

    assert (
        RouteIssueType.LOOP.value
        == "loop"
    )


def test_flow_break() -> None:
    """
    Deve possuir o
    valor FLOW_BREAK.
    """

    assert (
        RouteIssueType.FLOW_BREAK.value
        == "flow_break"
    )


def test_inconsistency() -> None:
    """
    Deve possuir o
    valor INCONSISTENCY.
    """

    assert (
        RouteIssueType.INCONSISTENCY.value
        == "inconsistency"
    )


def test_total_values() -> None:
    """
    Deve possuir
    seis tipos de
    problemas.
    """

    assert (
        len(
            RouteIssueType,
        )
        == 6
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    issue_type = (
        RouteIssueType.LOOP
    )

    assert isinstance(
        issue_type,
        RouteIssueType,
    )


