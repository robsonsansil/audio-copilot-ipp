"""
Testes unitários para Health.

Audio Copilot

I-110.9 — Health

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.health import Health


class TestHealth:
    """
    Testes da classe Health.
    """

    def test_creates_health(self) -> None:
        """
        Deve criar uma instância de Health corretamente.
        """
        health = Health(
            status="ONLINE",
            description="Driver is running.",
        )

        assert health.status == "ONLINE"
        assert health.description == "Driver is running."
        assert isinstance(health.id, str)
        assert len(health.id) > 0

    def test_generates_unique_ids(self) -> None:
        """
        Cada Health deve possuir um identificador único.
        """
        health1 = Health(
            status="ONLINE",
            description="Driver is running.",
        )

        health2 = Health(
            status="OFFLINE",
            description="Driver is unavailable.",
        )

        assert health1.id != health2.id

    def test_repr(self) -> None:
        """
        Deve gerar uma representação textual válida.
        """
        health = Health(
            status="ONLINE",
            description="Healthy.",
        )

        representation = repr(health)

        assert "Health" in representation
        assert health.id in representation
        assert "ONLINE" in representation
        assert "Healthy." in representation
