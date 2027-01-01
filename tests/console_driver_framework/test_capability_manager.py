"""
Testes unitários do módulo capability_manager.py.

Audio Copilot

I-110.8 — CapabilityManager

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.capability import (
    Capability,
)
from src.console_driver_framework.capability_exception import (
    InvalidCapabilityError,
)
from src.console_driver_framework.capability_manager import (
    CapabilityManager,
)
from src.console_driver_framework.capability_result import (
    CapabilityResult,
)


class TestCapabilityManager:
    """
    Testes da classe CapabilityManager.
    """

    def test_initialize_returns_success_result(
        self,
    ) -> None:
        """
        Deve inicializar uma Capability com sucesso.
        """
        manager = CapabilityManager()

        capability = Capability(
            name="mute",
            description="Supports channel mute operation.",
        )

        result = manager.initialize(capability)

        assert isinstance(result, CapabilityResult)
        assert result.success is True
        assert (
            result.message
            == "Capability initialized successfully."
        )
        assert result.capability_id == capability.id

    def test_initialize_none_raises_invalid_capability_error(
        self,
    ) -> None:
        """
        Deve lançar InvalidCapabilityError quando a
        Capability for None.
        """
        manager = CapabilityManager()

        with pytest.raises(InvalidCapabilityError):
            manager.initialize(None)

    def test_repr(self) -> None:
        """
        Deve retornar uma representação textual válida.
        """
        manager = CapabilityManager()

        assert repr(manager) == "CapabilityManager()"
