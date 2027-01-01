"""
Testes unitários do MockDriverExecutor.

Audio Copilot

I-110.10 — MockDriverExecutor
"""

from __future__ import annotations

from src.console_driver_framework.mock_driver import (
    MockDriver,
)
from src.console_driver_framework.mock_driver_executor import (
    MockDriverExecutor,
)
from src.console_driver_framework.mock_driver_manager import (
    MockDriverManager,
)
from src.console_driver_framework.mock_driver_result import (
    MockDriverResult,
)


class TestMockDriverExecutor:
    """
    Testes da classe MockDriverExecutor.
    """

    def test_execute_returns_success_result(self) -> None:
        """
        Deve executar a operação e retornar sucesso.
        """
        manager = MockDriverManager()
        executor = MockDriverExecutor(manager)

        driver = MockDriver(
            name="Reference Driver",
            version="1.0.0",
        )

        result = executor.execute(driver)

        assert isinstance(result, MockDriverResult)
        assert result.success is True
        assert (
            result.message
            == "MockDriver initialized successfully."
        )
        assert result.driver_id == driver.id

    def test_execute_uses_manager(self) -> None:
        """
        Deve utilizar o MockDriverManager para executar
        a operação.
        """
        manager = MockDriverManager()
        executor = MockDriverExecutor(manager)

        driver = MockDriver(
            name="Reference Driver",
            version="1.0.0",
        )

        result = executor.execute(driver)

        expected = manager.initialize(driver)

        assert result == expected

    def test_repr(self) -> None:
        """
        Deve retornar uma representação textual válida.
        """
        manager = MockDriverManager()
        executor = MockDriverExecutor(manager)

        assert (
            repr(executor)
            == "MockDriverExecutor(manager=MockDriverManager)"
        )
