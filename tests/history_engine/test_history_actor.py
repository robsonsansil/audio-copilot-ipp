"""
Testes do
HistoryActor.
"""

from history_engine.history_actor import (
    HistoryActor,
)


def test_operator_value() -> None:
    """
    Deve possuir o
    valor correto.
    """

    assert (
        HistoryActor.OPERATOR.value
        == "operator"
    )


def test_ai_value() -> None:
    """
    Deve possuir o
    valor correto.
    """

    assert (
        HistoryActor.AI.value
        == "ai"
    )


def test_snapshot_value() -> None:
    """
    Deve possuir o
    valor correto.
    """

    assert (
        HistoryActor.SNAPSHOT.value
        == "snapshot"
    )


def test_automation_value() -> None:
    """
    Deve possuir o
    valor correto.
    """

    assert (
        HistoryActor.AUTOMATION.value
        == "automation"
    )


def test_is_operator() -> None:
    """
    Deve identificar
    operador.
    """

    assert (
        HistoryActor.OPERATOR.is_operator
        is True
    )

    assert (
        HistoryActor.AI.is_operator
        is False
    )


def test_is_ai() -> None:
    """
    Deve identificar
    IA.
    """

    assert (
        HistoryActor.AI.is_ai
        is True
    )

    assert (
        HistoryActor.OPERATOR.is_ai
        is False
    )


def test_is_snapshot() -> None:
    """
    Deve identificar
    snapshot.
    """

    assert (
        HistoryActor.SNAPSHOT.is_snapshot
        is True
    )

    assert (
        HistoryActor.AUTOMATION.is_snapshot
        is False
    )


def test_is_automation() -> None:
    """
    Deve identificar
    automação.
    """

    assert (
        HistoryActor.AUTOMATION.is_automation
        is True
    )

    assert (
        HistoryActor.OPERATOR.is_automation
        is False
    )


def test_label() -> None:
    """
    Deve retornar
    label amigável.
    """

    assert (
        HistoryActor.OPERATOR.label
        == "Operator"
    )

    assert (
        HistoryActor.AI.label
        == "Ai"
    )

    assert (
        HistoryActor.SNAPSHOT.label
        == "Snapshot"
    )

    assert (
        HistoryActor.AUTOMATION.label
        == "Automation"
    )


def test_str() -> None:
    """
    Deve converter
    para string.
    """

    assert (
        str(
            HistoryActor.OPERATOR
        )
        == "operator"
    )

    assert (
        str(
            HistoryActor.AI
        )
        == "ai"
    )

    assert (
        str(
            HistoryActor.SNAPSHOT
        )
        == "snapshot"
    )

    assert (
        str(
            HistoryActor.AUTOMATION
        )
        == "automation"
    )


