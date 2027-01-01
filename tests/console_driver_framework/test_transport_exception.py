"""
Testes unitários para as exceções do Transport.

Audio Copilot

I-110.7 — Transport Exceptions

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.transport_exception import (
    InvalidTransportError,
    TransportError,
    TransportInitializationError,
)


class TestTransportError:
    """
    Testes da exceção base TransportError.
    """

    def test_inherits_from_exception(self) -> None:
        """
        TransportError deve herdar de Exception.
        """
        assert issubclass(TransportError, Exception)

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar TransportError.
        """
        with pytest.raises(TransportError):
            raise TransportError("Transport error.")


class TestInvalidTransportError:
    """
    Testes da exceção InvalidTransportError.
    """

    def test_inherits_from_transport_error(self) -> None:
        """
        InvalidTransportError deve herdar de TransportError.
        """
        assert issubclass(
            InvalidTransportError,
            TransportError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar InvalidTransportError.
        """
        with pytest.raises(InvalidTransportError):
            raise InvalidTransportError(
                "Invalid transport."
            )


class TestTransportInitializationError:
    """
    Testes da exceção TransportInitializationError.
    """

    def test_inherits_from_transport_error(self) -> None:
        """
        TransportInitializationError deve herdar de
        TransportError.
        """
        assert issubclass(
            TransportInitializationError,
            TransportError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar
        TransportInitializationError.
        """
        with pytest.raises(
            TransportInitializationError
        ):
            raise TransportInitializationError(
                "Transport initialization failed."
            )
