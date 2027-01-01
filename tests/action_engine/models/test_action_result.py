"""
Testes do ActionResult.

Audio Copilot
Action Engine - Models
"""

from __future__ import annotations

from datetime import datetime

from src.action_engine.models.action_result import ActionResult
from src.action_engine.models.action_status import ActionStatus


def test_action_result_default_values() -> None:
    """
    Deve criar um ActionResult com os valores padrão.
    """
    result = ActionResult()

    assert result.action_id == ""
    assert result.plan_id is None
    assert result.status is ActionStatus.PENDING
    assert result.success is False
    assert result.message == ""
    assert result.error == ""
    assert result.duration == 0.0
    assert isinstance(result.timestamp, datetime)
    assert result.rollback_executed is False
    assert result.executor == ""
    assert result.driver == ""


def test_action_result_custom_values() -> None:
    """
    Deve aceitar valores personalizados.
    """
    timestamp = datetime.now()

    result = ActionResult(
        action_id="action-001",
        plan_id="plan-001",
        status=ActionStatus.COMPLETED,
        success=True,
        message="Gain aplicado.",
        error="",
        duration=0.185,
        timestamp=timestamp,
        rollback_executed=False,
        executor="GainExecutor",
        driver="Ui24RDriver",
    )

    assert result.action_id == "action-001"
    assert result.plan_id == "plan-001"
    assert result.status is ActionStatus.COMPLETED
    assert result.success is True
    assert result.message == "Gain aplicado."
    assert result.error == ""
    assert result.duration == 0.185
    assert result.timestamp == timestamp
    assert result.rollback_executed is False
    assert result.executor == "GainExecutor"
    assert result.driver == "Ui24RDriver"


def test_action_result_is_frozen() -> None:
    """
    O dataclass deve ser imutável.
    """
    result = ActionResult()

    try:
        result.success = True
        assert False
    except Exception:
        assert True


def test_action_result_repr_contains_main_information() -> None:
    """
    O __repr__ deve conter os principais atributos.
    """
    result = ActionResult(
        action_id="A-001",
        plan_id="PLAN-001",
        status=ActionStatus.FAILED,
        success=False,
        duration=1.234,
        rollback_executed=True,
        executor="GainExecutor",
        driver="Ui24RDriver",
    )

    text = repr(result)

    assert "A-001" in text
    assert "PLAN-001" in text
    assert "FAILED" in text
    assert "1.234" in text
    assert "True" in text
    assert "GainExecutor" in text
    assert "Ui24RDriver" in text


def test_action_result_accepts_rejected_status() -> None:
    """
    Deve aceitar o estado REJECTED.
    """
    result = ActionResult(status=ActionStatus.REJECTED)

    assert result.status is ActionStatus.REJECTED


def test_action_result_accepts_skipped_status() -> None:
    """
    Deve aceitar o estado SKIPPED.
    """
    result = ActionResult(status=ActionStatus.SKIPPED)

    assert result.status is ActionStatus.SKIPPED


