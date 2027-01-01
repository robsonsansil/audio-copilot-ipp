"""
Audio Copilot

Testes do
ChangeSeverity.
"""

from change_detector.change_severity import (
    ChangeSeverity,
)


def test_low() -> None:
    """
    Deve possuir a
    severidade LOW.
    """

    assert (
        ChangeSeverity.LOW
        == "low"
    )


def test_medium() -> None:
    """
    Deve possuir a
    severidade
    MEDIUM.
    """

    assert (
        ChangeSeverity.MEDIUM
        == "medium"
    )


def test_high() -> None:
    """
    Deve possuir a
    severidade
    HIGH.
    """

    assert (
        ChangeSeverity.HIGH
        == "high"
    )


def test_critical() -> None:
    """
    Deve possuir a
    severidade
    CRITICAL.
    """

    assert (
        ChangeSeverity.CRITICAL
        == "critical"
    )


def test_total_severities() -> None:
    """
    Deve possuir
    quatro níveis de
    severidade.
    """

    assert (
        len(
            ChangeSeverity,
        )
        == 4
    )


def test_instance() -> None:
    """
    Deve ser uma
    enumeração
    válida.
    """

    assert isinstance(
        ChangeSeverity.LOW,
        ChangeSeverity,
    )


