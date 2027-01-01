"""
Testes unitários das exceções do Mock Driver.

Audio Copilot

I-110.10 — Mock Driver Exceptions
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.mock_driver_exception import (
    InvalidMockDriverError,
    MockDriverError,
    MockDriverInitializationError,
)


class TestMockDriverError:
    """
    Testes da exceção base MockDriverError.
    """

    def test_inherits_from_exception(self) -> None:
        """
        Deve herdar de Exception.
        """
        assert issubclass(MockDriverError, Exception)

    def test_can_be_raised(self) -> None:
        """
        Deve permitir lançamento da exceção.
        """
        with pytest.raises(MockDriverError):
            raise MockDriverError("Mock Driver error.")


class TestInvalidMockDriverError:
    """
    Testes da exceção InvalidMockDriverError.
    """

    def test_inherits_from_mock_driver_error(self) -> None:
        """
        Deve herdar de MockDriverError.
        """
        assert issubclass(
            InvalidMockDriverError,
            MockDriverError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve permitir lançamento da exceção.
        """
        with pytest.raises(InvalidMockDriverError):
            raise InvalidMockDriverError(
                "Invalid MockDriver."
            )


class TestMockDriverInitializationError:
    """
    Testes da exceção MockDriverInitializationError.
    """

    def test_inherits_from_mock_driver_error(self) -> None:
        """
        Deve herdar de MockDriverError.
        """
        assert issubclass(
            MockDriverInitializationError,
            MockDriverError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve permitir lançamento da exceção.
        """
        with pytest.raises(
            MockDriverInitializationError
        ):
            raise MockDriverInitializationError(
                "Initialization failed."
            )
