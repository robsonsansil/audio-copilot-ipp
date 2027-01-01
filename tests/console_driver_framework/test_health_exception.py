"""
Testes unitários para as exceções de Health.

Audio Copilot

I-110.9 — Health Exceptions

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.health_exception import (
    HealthError,
    HealthInitializationError,
    InvalidHealthError,
)


class TestHealthError:
    """
    Testes da exceção base HealthError.
    """

    def test_inherits_from_exception(self) -> None:
        """
        HealthError deve herdar de Exception.
        """
        assert issubclass(HealthError, Exception)

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar HealthError.
        """
        with pytest.raises(HealthError):
            raise HealthError("Health error.")


class TestInvalidHealthError:
    """
    Testes da exceção InvalidHealthError.
    """

    def test_inherits_from_health_error(self) -> None:
        """
        InvalidHealthError deve herdar de HealthError.
        """
        assert issubclass(
            InvalidHealthError,
            HealthError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar InvalidHealthError.
        """
        with pytest.raises(InvalidHealthError):
            raise InvalidHealthError(
                "Invalid health."
            )


class TestHealthInitializationError:
    """
    Testes da exceção HealthInitializationError.
    """

    def test_inherits_from_health_error(self) -> None:
        """
        HealthInitializationError deve herdar de HealthError.
        """
        assert issubclass(
            HealthInitializationError,
            HealthError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar HealthInitializationError.
        """
        with pytest.raises(
            HealthInitializationError
        ):
            raise HealthInitializationError(
                "Initialization failed."
            )
