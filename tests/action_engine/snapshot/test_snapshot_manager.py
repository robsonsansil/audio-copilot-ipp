"""
Audio Copilot IPP
Action Engine - M2.6 Snapshot Manager

test_snapshot_manager.py

Testes unitários do SnapshotManager.

Autor: Audio Copilot IPP
"""

from __future__ import annotations

import pytest

from src.action_engine.snapshot.snapshot import Snapshot
from src.action_engine.snapshot.snapshot_exception import SnapshotError
from src.action_engine.snapshot.snapshot_manager import SnapshotManager


def create_snapshot(snapshot_id: str = "snap-001") -> Snapshot:
    """
    Cria um Snapshot para testes.
    """
    return Snapshot(
        snapshot_id=snapshot_id,
        state={
            "channel": 1,
            "gain": 20.0,
        },
    )


def test_create_manager() -> None:
    """
    Deve criar o SnapshotManager vazio.
    """
    manager = SnapshotManager()

    assert manager.size() == 0


def test_create_snapshot() -> None:
    """
    Deve registrar um Snapshot.
    """
    manager = SnapshotManager()
    snapshot = create_snapshot()

    manager.create(snapshot)

    assert manager.size() == 1
    assert manager.get(snapshot.snapshot_id) is snapshot


def test_create_multiple_snapshots() -> None:
    """
    Deve registrar múltiplos Snapshots.
    """
    manager = SnapshotManager()

    s1 = create_snapshot("s1")
    s2 = create_snapshot("s2")

    manager.create(s1)
    manager.create(s2)

    assert manager.size() == 2


def test_get_snapshot() -> None:
    """
    Deve recuperar um Snapshot existente.
    """
    manager = SnapshotManager()
    snapshot = create_snapshot()

    manager.create(snapshot)

    recovered = manager.get(snapshot.snapshot_id)

    assert recovered is snapshot


def test_get_unknown_snapshot() -> None:
    """
    Deve lançar exceção para Snapshot inexistente.
    """
    manager = SnapshotManager()

    with pytest.raises(SnapshotError):
        manager.get("unknown")


def test_confirm_snapshot() -> None:
    """
    Deve confirmar um Snapshot removendo-o do armazenamento.
    """
    manager = SnapshotManager()
    snapshot = create_snapshot()

    manager.create(snapshot)

    manager.confirm(snapshot.snapshot_id)

    assert manager.size() == 0

    with pytest.raises(SnapshotError):
        manager.get(snapshot.snapshot_id)


def test_confirm_unknown_snapshot() -> None:
    """
    Confirmar Snapshot inexistente deve gerar exceção.
    """
    manager = SnapshotManager()

    with pytest.raises(SnapshotError):
        manager.confirm("unknown")


def test_discard_snapshot() -> None:
    """
    Deve descartar um Snapshot existente.
    """
    manager = SnapshotManager()
    snapshot = create_snapshot()

    manager.create(snapshot)

    manager.discard(snapshot.snapshot_id)

    assert manager.size() == 0

    with pytest.raises(SnapshotError):
        manager.get(snapshot.snapshot_id)


def test_discard_unknown_snapshot() -> None:
    """
    Descartar Snapshot inexistente deve gerar exceção.
    """
    manager = SnapshotManager()

    with pytest.raises(SnapshotError):
        manager.discard("unknown")


def test_snapshot_reference_is_preserved() -> None:
    """
    A referência do Snapshot deve ser preservada.
    """
    manager = SnapshotManager()
    snapshot = create_snapshot()

    manager.create(snapshot)

    assert manager.get(snapshot.snapshot_id) is snapshot


def test_snapshot_is_not_modified() -> None:
    """
    O Snapshot não deve ser alterado pelo manager.
    """
    manager = SnapshotManager()
    snapshot = create_snapshot()

    manager.create(snapshot)

    recovered = manager.get(snapshot.snapshot_id)

    assert recovered.snapshot_id == snapshot.snapshot_id
    assert recovered.state is snapshot.state


def test_create_invalid_snapshot() -> None:
    """
    Deve rejeitar objetos inválidos.
    """
    manager = SnapshotManager()

    with pytest.raises(SnapshotError):
        manager.create(object())  # type: ignore[arg-type]


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """
    manager = SnapshotManager()

    text = repr(manager)

    assert "SnapshotManager" in text