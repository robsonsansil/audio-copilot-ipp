"""
Testes para decision_status.py
"""

from __future__ import annotations

import pytest

from src.decision_engine.decision_status import DecisionStatus


def test_status_values() -> None:
    """
    Verifica os valores dos estados.
    """

    assert DecisionStatus.SUCCESS.value == "SUCCESS"
    assert DecisionStatus.FAILURE.value == "FAILURE"


def test_success_property() -> None:
    """
    SUCCESS deve indicar sucesso.
    """

    assert DecisionStatus.SUCCESS.is_success
    assert not DecisionStatus.SUCCESS.is_failure


def test_failure_property() -> None:
    """
    FAILURE deve indicar falha.
    """

    assert DecisionStatus.FAILURE.is_failure
    assert not DecisionStatus.FAILURE.is_success


def test_string_conversion() -> None:
    """
    Conversão para string.
    """

    assert str(DecisionStatus.SUCCESS) == "SUCCESS"
    assert str(DecisionStatus.FAILURE) == "FAILURE"


def test_lookup_by_value() -> None:
    """
    Lookup pelo valor textual.
    """

    assert DecisionStatus("SUCCESS") is DecisionStatus.SUCCESS
    assert DecisionStatus("FAILURE") is DecisionStatus.FAILURE


def test_lookup_invalid_value() -> None:
    """
    Valor inválido deve gerar ValueError.
    """

    with pytest.raises(ValueError):
        DecisionStatus("INVALID")


def test_total_status() -> None:
    """
    Evita remoção acidental de estados.
    """

    assert len(DecisionStatus) == 2


