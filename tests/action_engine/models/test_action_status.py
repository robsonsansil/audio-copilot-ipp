"""
Audio Copilot
Tests - ActionStatus

Testes oficiais do enum ActionStatus.
"""

from __future__ import annotations

from src.action_engine.models.action_status import ActionStatus


def test_action_status_is_enum() -> None:
    """Todos os estados devem existir."""

    assert isinstance(ActionStatus.PENDING, ActionStatus)
    assert isinstance(ActionStatus.VALIDATING, ActionStatus)
    assert isinstance(ActionStatus.QUEUED, ActionStatus)
    assert isinstance(ActionStatus.RUNNING, ActionStatus)
    assert isinstance(ActionStatus.COMPLETED, ActionStatus)
    assert isinstance(ActionStatus.FAILED, ActionStatus)
    assert isinstance(ActionStatus.REJECTED, ActionStatus)
    assert isinstance(ActionStatus.SKIPPED, ActionStatus)
    assert isinstance(ActionStatus.ROLLED_BACK, ActionStatus)
    assert isinstance(ActionStatus.CANCELLED, ActionStatus)


def test_action_status_values() -> None:
    """Os valores oficiais devem permanecer estáveis."""

    assert ActionStatus.PENDING.value == "PENDING"
    assert ActionStatus.VALIDATING.value == "VALIDATING"
    assert ActionStatus.QUEUED.value == "QUEUED"
    assert ActionStatus.RUNNING.value == "RUNNING"
    assert ActionStatus.COMPLETED.value == "COMPLETED"
    assert ActionStatus.FAILED.value == "FAILED"
    assert ActionStatus.REJECTED.value == "REJECTED"
    assert ActionStatus.SKIPPED.value == "SKIPPED"
    assert ActionStatus.ROLLED_BACK.value == "ROLLED_BACK"
    assert ActionStatus.CANCELLED.value == "CANCELLED"


def test_action_status_str() -> None:
    """__str__ deve retornar exatamente o valor do enum."""

    assert str(ActionStatus.PENDING) == "PENDING"
    assert str(ActionStatus.VALIDATING) == "VALIDATING"
    assert str(ActionStatus.QUEUED) == "QUEUED"
    assert str(ActionStatus.RUNNING) == "RUNNING"
    assert str(ActionStatus.COMPLETED) == "COMPLETED"
    assert str(ActionStatus.FAILED) == "FAILED"
    assert str(ActionStatus.REJECTED) == "REJECTED"
    assert str(ActionStatus.SKIPPED) == "SKIPPED"
    assert str(ActionStatus.ROLLED_BACK) == "ROLLED_BACK"
    assert str(ActionStatus.CANCELLED) == "CANCELLED"


def test_action_status_from_string() -> None:
    """O enum deve permitir construção a partir do valor textual."""

    assert ActionStatus("PENDING") is ActionStatus.PENDING
    assert ActionStatus("VALIDATING") is ActionStatus.VALIDATING
    assert ActionStatus("QUEUED") is ActionStatus.QUEUED
    assert ActionStatus("RUNNING") is ActionStatus.RUNNING
    assert ActionStatus("COMPLETED") is ActionStatus.COMPLETED
    assert ActionStatus("FAILED") is ActionStatus.FAILED
    assert ActionStatus("REJECTED") is ActionStatus.REJECTED
    assert ActionStatus("SKIPPED") is ActionStatus.SKIPPED
    assert ActionStatus("ROLLED_BACK") is ActionStatus.ROLLED_BACK
    assert ActionStatus("CANCELLED") is ActionStatus.CANCELLED


def test_action_status_total_members() -> None:
    """A quantidade oficial de estados não deve mudar sem revisão arquitetural."""

    assert len(ActionStatus) == 10


def test_action_status_iteration_order() -> None:
    """A ordem dos estados representa o ciclo oficial da arquitetura."""

    assert list(ActionStatus) == [
        ActionStatus.PENDING,
        ActionStatus.VALIDATING,
        ActionStatus.QUEUED,
        ActionStatus.RUNNING,
        ActionStatus.COMPLETED,
        ActionStatus.FAILED,
        ActionStatus.REJECTED,
        ActionStatus.SKIPPED,
        ActionStatus.ROLLED_BACK,
        ActionStatus.CANCELLED,
    ]


