"""
Testes unitários para HealthExecutor.

Audio Copilot

I-110.9 — HealthExecutor

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.health import Health
from src.console_driver_framework.health_executor import (
    HealthExecutor,
)
from src.console_driver_framework.health_manager import (
    HealthManager,
)
from src.console_driver_framework.health_result import (
    HealthResult,
)


class TestHealthExecutor:
    """
    Testes da classe HealthExecutor.
    """

    def test_execute_returns_success_result(self) -> None:
        """
        Deve retornar um HealthResult de sucesso.
        """
        manager = HealthManager()
        executor = HealthExecutor(manager)

        health = Health(
            status="ONLINE",
            description="Driver is running.",
        )

        result = executor.execute(health)

        assert isinstance(result, HealthResult)
        assert result.success is True
        assert (
            result.message
            == "Health initialized successfully."
        )
        assert result.health_id == health.id

    def test_execute_uses_manager(self) -> None:
        """
        Deve utilizar o HealthManager para executar a operação.
        """
        manager = HealthManager()
        executor = HealthExecutor(manager)

        health = Health(
            status="ONLINE",
            description="Healthy.",
        )

        expected = manager.initialize(health)
        result = executor.execute(health)

        assert result == expected

    def test_repr(self) -> None:
        """
        Deve gerar uma representação textual válida.
        """
        manager = HealthManager()
        executor = HealthExecutor(manager)

        assert (
            repr(executor)
            == "HealthExecutor(manager=HealthManager)"
        )
