"""
Testes unitários para HealthManager.

Audio Copilot

I-110.9 — HealthManager

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.health import Health
from src.console_driver_framework.health_exception import (
    InvalidHealthError,
)
from src.console_driver_framework.health_manager import (
    HealthManager,
)
from src.console_driver_framework.health_result import (
    HealthResult,
)


class TestHealthManager:
    """
    Testes da classe HealthManager.
    """

    def test_initialize_returns_success_result(self) -> None:
        """
        Deve retornar um HealthResult de sucesso.
        """
        manager = HealthManager()

        health = Health(
            status="ONLINE",
            description="Driver is running.",
        )

        result = manager.initialize(health)

        assert isinstance(result, HealthResult)
        assert result.success is True
        assert (
            result.message
            == "Health initialized successfully."
        )
        assert result.health_id == health.id

    def test_initialize_none_raises_invalid_health_error(
        self,
    ) -> None:
        """
        Deve lançar InvalidHealthError quando Health for None.
        """
        manager = HealthManager()

        with pytest.raises(
            InvalidHealthError,
            match="Health cannot be None.",
        ):
            manager.initialize(None)

    def test_repr(self) -> None:
        """
        Deve gerar uma representação textual válida.
        """
        manager = HealthManager()

        assert repr(manager) == "HealthManager()"
