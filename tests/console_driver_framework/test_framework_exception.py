"""
Audio Copilot

I-110.1 — Framework Exceptions

Testes das exceções oficiais do Console Driver Framework.

Valida a hierarquia das exceções utilizadas pelo Framework Core,
garantindo que todas herdem corretamente da exceção base e possam
ser lançadas normalmente.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.framework_exception import (
    FrameworkError,
    FrameworkInitializationError,
    InvalidFrameworkError,
)


class TestFrameworkError:
    """
    Testes da exceção FrameworkError.
    """

    def test_inherits_from_exception(self) -> None:
        """
        Deve herdar de Exception.
        """
        assert issubclass(FrameworkError, Exception)

    def test_can_be_raised(self) -> None:
        """
        Deve permitir lançamento da exceção.
        """
        with pytest.raises(FrameworkError):
            raise FrameworkError("Framework error.")


class TestInvalidFrameworkError:
    """
    Testes da exceção InvalidFrameworkError.
    """

    def test_inherits_from_framework_error(self) -> None:
        """
        Deve herdar de FrameworkError.
        """
        assert issubclass(
            InvalidFrameworkError,
            FrameworkError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve permitir lançamento da exceção.
        """
        with pytest.raises(InvalidFrameworkError):
            raise InvalidFrameworkError(
                "Invalid framework."
            )


class TestFrameworkInitializationError:
    """
    Testes da exceção FrameworkInitializationError.
    """

    def test_inherits_from_framework_error(self) -> None:
        """
        Deve herdar de FrameworkError.
        """
        assert issubclass(
            FrameworkInitializationError,
            FrameworkError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve permitir lançamento da exceção.
        """
        with pytest.raises(
            FrameworkInitializationError
        ):
            raise FrameworkInitializationError(
                "Framework initialization failed."
            )


