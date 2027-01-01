"""
Testes unitários do módulo capability_executor.py.

Audio Copilot

I-110.8 — CapabilityExecutor

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.capability import (
    Capability,
)
from src.console_driver_framework.capability_executor import (
    CapabilityExecutor,
)
from src.console_driver_framework.capability_manager import (
    CapabilityManager,
)
from src.console_driver_framework.capability_result import (
    CapabilityResult,
)


class TestCapabilityExecutor:
    """
    Testes da classe CapabilityExecutor.
    """

    def test_execute_returns_success_result(
        self,
    ) -> None:
        """
        Deve executar a operação e retornar um CapabilityResult.
        """
        manager = CapabilityManager()
        executor = CapabilityExecutor(manager)

        capability = Capability(
            name="mute",
            description="Supports channel mute operation.",
        )

        result = executor.execute(capability)

        assert isinstance(result, CapabilityResult)
        assert result.success is True
        assert (
            result.message
            == "Capability initialized successfully."
        )
        assert result.capability_id == capability.id

    def test_execute_uses_manager(
        self,
    ) -> None:
        """
        Deve delegar a operação ao CapabilityManager.
        """
        manager = CapabilityManager()
        executor = CapabilityExecutor(manager)

        capability = Capability(
            name="gain",
            description="Supports gain control.",
        )

        expected = manager.initialize(capability)
        result = executor.execute(capability)

        assert result == expected

    def test_repr(self) -> None:
        """
        Deve retornar uma representação textual válida.
        """
        manager = CapabilityManager()
        executor = CapabilityExecutor(manager)

        assert (
            repr(executor)
            == "CapabilityExecutor(manager=CapabilityManager)"
        )
