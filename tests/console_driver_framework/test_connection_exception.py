"""
Audio Copilot

I-110.5 — Connection Exceptions

Testes unitários das exceções oficiais do Connection Manager.

Nesta etapa (I-110.5), são verificadas apenas as relações de herança
e o comportamento básico das exceções utilizadas pelo Connection
Manager.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.connection_exception import (
    ConnectionError,
    ConnectionInitializationError,
    InvalidConnectionError,
)


class TestConnectionError:
    """
    Testes da exceção base do Connection Manager.
    """

    def test_inherits_from_exception(self) -> None:
        """
        ConnectionError deve herdar de Exception.
        """
        assert issubclass(ConnectionError, Exception)

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar ConnectionError.
        """
        with pytest.raises(ConnectionError):
            raise ConnectionError("Connection error.")


class TestInvalidConnectionError:
    """
    Testes da exceção InvalidConnectionError.
    """

    def test_inherits_from_connection_error(self) -> None:
        """
        InvalidConnectionError deve herdar de ConnectionError.
        """
        assert issubclass(
            InvalidConnectionError,
            ConnectionError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar InvalidConnectionError.
        """
        with pytest.raises(InvalidConnectionError):
            raise InvalidConnectionError(
                "Connection cannot be None."
            )


class TestConnectionInitializationError:
    """
    Testes da exceção ConnectionInitializationError.
    """

    def test_inherits_from_connection_error(self) -> None:
        """
        ConnectionInitializationError deve herdar de
        ConnectionError.
        """
        assert issubclass(
            ConnectionInitializationError,
            ConnectionError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar
        ConnectionInitializationError.
        """
        with pytest.raises(
            ConnectionInitializationError
        ):
            raise ConnectionInitializationError(
                "Connection initialization failed."
            )

