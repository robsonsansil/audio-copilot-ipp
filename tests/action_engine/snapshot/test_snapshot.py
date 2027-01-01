"""
Audio Copilot

M2.4 — Snapshot

Testes unitários da classe Snapshot.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.action_engine.snapshot.snapshot import Snapshot


class TestSnapshot:
    """
    Testes da classe Snapshot.
    """

    def test_creates_snapshot(self):
        """
        Deve criar um Snapshot corretamente.
        """
        snapshot = Snapshot(
            state={
                "channel": 1,
                "gain": -12.0,
            }
        )

        assert snapshot.state == {
            "channel": 1,
            "gain": -12.0,
        }

        assert isinstance(snapshot.id, str)
        assert snapshot.id != ""
        assert snapshot.created_at is not None

    def test_generates_unique_ids(self):
        """
        Cada Snapshot deve possuir um identificador único.
        """
        snapshot1 = Snapshot(state={})
        snapshot2 = Snapshot(state={})

        assert snapshot1.id != snapshot2.id

    def test_repr(self):
        """
        __repr__ deve conter o nome da classe e o id.
        """
        snapshot = Snapshot(state={})

        representation = repr(snapshot)

        assert "Snapshot" in representation
        assert snapshot.id in representation


