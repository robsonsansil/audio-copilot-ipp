"""
Testes unitários do módulo capability_exception.py.

Audio Copilot

I-110.8 — Capability Exceptions

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.capability_exception import (
    CapabilityError,
    CapabilityInitializationError,
    InvalidCapabilityError,
)


class TestCapabilityError:
    """
    Testes da exceção base CapabilityError.
    """

    def test_inherits_from_exception(self) -> None:
        """
        CapabilityError deve herdar de Exception.
        """
        assert issubclass(CapabilityError, Exception)

    def test_can_be_raised(self) -> None:
        """
        CapabilityError deve poder ser lançada.
        """
        with pytest.raises(CapabilityError):
            raise CapabilityError("Capability error.")


class TestInvalidCapabilityError:
    """
    Testes da exceção InvalidCapabilityError.
    """

    def test_inherits_from_capability_error(self) -> None:
        """
        InvalidCapabilityError deve herdar de CapabilityError.
        """
        assert issubclass(
            InvalidCapabilityError,
            CapabilityError,
        )

    def test_can_be_raised(self) -> None:
        """
        InvalidCapabilityError deve poder ser lançada.
        """
        with pytest.raises(InvalidCapabilityError):
            raise InvalidCapabilityError(
                "Capability cannot be None."
            )


class TestCapabilityInitializationError:
    """
    Testes da exceção CapabilityInitializationError.
    """

    def test_inherits_from_capability_error(self) -> None:
        """
        CapabilityInitializationError deve herdar de
        CapabilityError.
        """
        assert issubclass(
            CapabilityInitializationError,
            CapabilityError,
        )

    def test_can_be_raised(self) -> None:
        """
        CapabilityInitializationError deve poder ser lançada.
        """
        with pytest.raises(
            CapabilityInitializationError
        ):
            raise CapabilityInitializationError(
                "Capability initialization failed."
            )
