"""
Testes unitários para as exceções do Discovery.

Audio Copilot

I-110.6 — Discovery Exceptions

Valida as exceções oficiais utilizadas pelo Discovery do
Console Driver Framework.

Nesta etapa (I-110.6), os testes verificam apenas:

- hierarquia das exceções;
- possibilidade de lançamento;
- herança correta.

Nenhuma descoberta de consoles é realizada.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.discovery_exception import (
    DiscoveryError,
    DiscoveryInitializationError,
    InvalidDiscoveryError,
)


class TestDiscoveryError:
    """
    Testes da exceção base DiscoveryError.
    """

    def test_inherits_from_exception(self) -> None:
        """
        Deve herdar de Exception.
        """
        assert issubclass(DiscoveryError, Exception)

    def test_can_be_raised(self) -> None:
        """
        Deve permitir lançamento da exceção.
        """
        with pytest.raises(DiscoveryError):
            raise DiscoveryError("Discovery error")


class TestInvalidDiscoveryError:
    """
    Testes da exceção InvalidDiscoveryError.
    """

    def test_inherits_from_discovery_error(self) -> None:
        """
        Deve herdar de DiscoveryError.
        """
        assert issubclass(
            InvalidDiscoveryError,
            DiscoveryError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve permitir lançamento da exceção.
        """
        with pytest.raises(InvalidDiscoveryError):
            raise InvalidDiscoveryError(
                "Invalid discovery."
            )


class TestDiscoveryInitializationError:
    """
    Testes da exceção DiscoveryInitializationError.
    """

    def test_inherits_from_discovery_error(self) -> None:
        """
        Deve herdar de DiscoveryError.
        """
        assert issubclass(
            DiscoveryInitializationError,
            DiscoveryError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve permitir lançamento da exceção.
        """
        with pytest.raises(
            DiscoveryInitializationError
        ):
            raise DiscoveryInitializationError(
                "Initialization failed."
            )

