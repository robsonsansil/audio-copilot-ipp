"""
Testes unitários do MockDriver.

Audio Copilot

I-110.10 — MockDriver
"""

from __future__ import annotations

from src.console_driver_framework.mock_driver import (
    MockDriver,
)


class TestMockDriver:
    """
    Testes da classe MockDriver.
    """

    def test_creates_mock_driver(self) -> None:
        """
        Deve criar um MockDriver corretamente.
        """
        driver = MockDriver(
            name="Reference Driver",
            version="1.0.0",
        )

        assert driver.name == "Reference Driver"
        assert driver.version == "1.0.0"
        assert isinstance(driver.id, str)
        assert driver.id != ""

    def test_generates_unique_ids(self) -> None:
        """
        Cada MockDriver deve possuir um ID único.
        """
        driver1 = MockDriver(
            name="Driver A",
            version="1.0.0",
        )

        driver2 = MockDriver(
            name="Driver B",
            version="1.0.0",
        )

        assert driver1.id != driver2.id

    def test_repr(self) -> None:
        """
        Deve retornar uma representação textual válida.
        """
        driver = MockDriver(
            name="Reference Driver",
            version="1.0.0",
        )

        representation = repr(driver)

        assert representation.startswith("MockDriver(")
        assert f"id='{driver.id}'" in representation
        assert "name='Reference Driver'" in representation
        assert "version='1.0.0'" in representation
