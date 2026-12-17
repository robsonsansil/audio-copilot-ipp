"""
Testes do módulo rollback_manager.py
"""

from copy import deepcopy

import pytest

from src.action_engine.rollback.rollback_exception import (
    InvalidSnapshotError,
)
from src.action_engine.rollback.rollback_manager import RollbackManager


def test_create_rollback_manager():
    """Deve criar um RollbackManager."""

    manager = RollbackManager()

    assert isinstance(manager, RollbackManager)


def test_rollback_success():
    """Rollback deve retornar True para Snapshot válido."""

    manager = RollbackManager()

    snapshot = {
        "channel": 1,
        "gain": 20,
        "mute": False,
    }

    assert manager.rollback(snapshot) is True


def test_snapshot_is_preserved():
    """Rollback não deve modificar o Snapshot."""

    manager = RollbackManager()

    snapshot = {
        "channel": 1,
        "gain": 20,
        "mute": False,
    }

    original = deepcopy(snapshot)

    manager.rollback(snapshot)

    assert snapshot == original


def test_snapshot_reference_is_preserved():
    """A referência do Snapshot deve permanecer a mesma."""

    manager = RollbackManager()

    snapshot = {
        "channel": 5,
        "eq": [0, -2, 3],
    }

    original_id = id(snapshot)

    manager.rollback(snapshot)

    assert id(snapshot) == original_id


def test_none_snapshot_raises_invalid_snapshot_error():
    """Snapshot None deve gerar InvalidSnapshotError."""

    manager = RollbackManager()

    with pytest.raises(InvalidSnapshotError):
        manager.rollback(None)


def test_repr():
    """repr() deve conter o nome da classe."""

    manager = RollbackManager()

    assert "RollbackManager" in repr(manager)