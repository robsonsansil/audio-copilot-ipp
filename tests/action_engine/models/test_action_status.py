"""
Audio Copilot IPP
Tests - ActionStatus

M2.1 — Models

Testes unitários da enumeração oficial ActionStatus.
"""

from __future__ import annotations

from action_engine.models.action_status import ActionStatus


def test_all_action_status_exist():
    """Todos os estados oficiais devem existir."""

    expected = {
        "PENDING",
        "VALIDATING",
        "QUEUED",
        "RUNNING",
        "COMPLETED",
        "FAILED",
        "ROLLED_BACK",
        "CANCELLED",
    }

    assert {item.name for item in ActionStatus} == expected


def test_enum_values():
    """Os valores da enumeração devem ser iguais aos nomes."""

    assert ActionStatus.PENDING.value == "PENDING"
    assert ActionStatus.VALIDATING.value == "VALIDATING"
    assert ActionStatus.QUEUED.value == "QUEUED"
    assert ActionStatus.RUNNING.value == "RUNNING"
    assert ActionStatus.COMPLETED.value == "COMPLETED"
    assert ActionStatus.FAILED.value == "FAILED"
    assert ActionStatus.ROLLED_BACK.value == "ROLLED_BACK"
    assert ActionStatus.CANCELLED.value == "CANCELLED"


def test_string_representation():
    """A representação textual deve retornar o valor da enumeração."""

    assert str(ActionStatus.PENDING) == "PENDING"
    assert str(ActionStatus.RUNNING) == "RUNNING"
    assert str(ActionStatus.COMPLETED) == "COMPLETED"
    assert str(ActionStatus.FAILED) == "FAILED"


def test_enum_lookup():
    """A enumeração deve permitir acesso pelo nome."""

    assert ActionStatus["PENDING"] is ActionStatus.PENDING
    assert ActionStatus["RUNNING"] is ActionStatus.RUNNING
    assert ActionStatus["FAILED"] is ActionStatus.FAILED
    assert ActionStatus["CANCELLED"] is ActionStatus.CANCELLED


def test_enum_count():
    """A quantidade de estados oficiais deve permanecer estável."""

    assert len(ActionStatus) == 8


def test_repr():
    """A representação padrão deve conter o nome da enumeração."""

    assert "ActionStatus.PENDING" in repr(ActionStatus.PENDING)