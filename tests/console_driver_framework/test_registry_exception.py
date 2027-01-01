"""
Audio Copilot

I-110.3 — Testes das Registry Exceptions

Testes unitários das exceções oficiais do Plugin Registry.

Nesta etapa (I-110.3), são verificadas apenas as relações de herança
e o comportamento básico das exceções utilizadas pelo Registry.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.registry_exception import (
    InvalidRegistryEntryError,
    RegistryError,
    RegistryInitializationError,
)


class TestRegistryError:
    """
    Testes da exceção base do Registry.
    """

    def test_inherits_from_exception(self) -> None:
        """
        RegistryError deve herdar de Exception.
        """
        assert issubclass(RegistryError, Exception)

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar RegistryError.
        """
        with pytest.raises(RegistryError):
            raise RegistryError("Registry error.")


class TestInvalidRegistryEntryError:
    """
    Testes da exceção InvalidRegistryEntryError.
    """

    def test_inherits_from_registry_error(self) -> None:
        """
        InvalidRegistryEntryError deve herdar de RegistryError.
        """
        assert issubclass(
            InvalidRegistryEntryError,
            RegistryError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar InvalidRegistryEntryError.
        """
        with pytest.raises(InvalidRegistryEntryError):
            raise InvalidRegistryEntryError(
                "Registry entry cannot be None."
            )


class TestRegistryInitializationError:
    """
    Testes da exceção RegistryInitializationError.
    """

    def test_inherits_from_registry_error(self) -> None:
        """
        RegistryInitializationError deve herdar de RegistryError.
        """
        assert issubclass(
            RegistryInitializationError,
            RegistryError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar RegistryInitializationError.
        """
        with pytest.raises(
            RegistryInitializationError
        ):
            raise RegistryInitializationError(
                "Registry initialization failed."
            )

