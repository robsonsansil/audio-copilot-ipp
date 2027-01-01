"""
Testes unitários do MockDriverManager.

Audio Copilot

I-110.10 — MockDriverManager
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.mock_driver import (
    MockDriver,
)
from src.console_driver_framework.mock_driver_exception import (
    InvalidMockDriverError,
)
from src.console_driver_framework.mock_driver_manager import (
    MockDriverManager,
)
from src.console_driver_framework.mock_driver_result import (
    MockDriverResult,
)


class TestMockDriverManager:
    """
    Testes da classe MockDriverManager.
    """

    def test_initialize_returns_success_result(self) -> None:
        """
        Deve inicializar um MockDriver com sucesso.
        """
        manager = MockDriverManager()

        driver = MockDriver(
            name="Reference Driver",
            version="1.0.0",
        )

        result = manager.initialize(driver)

        assert isinstance(result, MockDriverResult)
        assert result.success is True
        assert (
            result.message
            == "MockDriver initialized successfully."
        )
        assert result.driver_id == driver.id

    def test_initialize_none_raises_invalid_mock_driver_error(
        self,
    ) -> None:
        """
        Deve lançar InvalidMockDriverError quando o
        MockDriver for None.
        """
        manager = MockDriverManager()

        with pytest.raises(InvalidMockDriverError):
            manager.initialize(None)

    def test_repr(self) -> None:
        """
        Deve retornar uma representação textual válida.
        """
        manager = MockDriverManager()

        assert repr(manager) == "MockDriverManager()"
