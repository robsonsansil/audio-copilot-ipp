"""
Audio Copilot IPP
Tests - ActionResult

M2.1 — Models

Testes unitários do modelo oficial ActionResult.
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError
from datetime import datetime

import pytest

from action_engine.models.action_result import ActionResult


def test_create_empty_result():
    """Deve criar um resultado utilizando os valores padrão."""

    result = ActionResult()

    assert result.success is False
    assert result.message == ""
    assert result.duration == 0.0
    assert isinstance(result.timestamp, datetime)
    assert result.rollback_executed is False
    assert result.executor == ""


def test_create_complete_result():
    """Deve criar um resultado completamente preenchido."""

    now = datetime.now()

    result = ActionResult(
        success=True,
        message="Ação executada com sucesso.",
        duration=0.257,
        timestamp=now,
        rollback_executed=False,
        executor="GainExecutor",
    )

    assert result.success is True
    assert result.message == "Ação executada com sucesso."
    assert result.duration == 0.257
    assert result.timestamp == now
    assert result.rollback_executed is False
    assert result.executor == "GainExecutor"


def test_result_is_frozen():
    """O modelo deve ser imutável."""

    result = ActionResult()

    with pytest.raises(FrozenInstanceError):
        result.success = True


def test_result_equality():
    """Dois resultados iguais devem ser considerados iguais."""

    now = datetime.now()

    r1 = ActionResult(
        success=True,
        message="OK",
        duration=0.150,
        timestamp=now,
        rollback_executed=False,
        executor="HPFExecutor",
    )

    r2 = ActionResult(
        success=True,
        message="OK",
        duration=0.150,
        timestamp=now,
        rollback_executed=False,
        executor="HPFExecutor",
    )

    assert r1 == r2


def test_repr():
    """A representação textual deve conter informações úteis."""

    result = ActionResult(
        success=True,
        message="Executado",
        duration=0.321,
        rollback_executed=True,
        executor="EQExecutor",
    )

    text = repr(result)

    assert "ActionResult" in text
    assert "success=True" in text
    assert "Executado" in text
    assert "rollback_executed=True" in text
    assert "EQExecutor" in text