"""
Audio Copilot

I-110.4 — Loader Exceptions

Testes unitários das exceções oficiais do Plugin Loader.

Nesta etapa (I-110.4), são verificadas apenas as relações de herança
e o comportamento básico das exceções utilizadas pelo Loader.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.loader_exception import (
    InvalidLoaderError,
    LoaderError,
    LoaderInitializationError,
)


class TestLoaderError:
    """
    Testes da exceção base do Loader.
    """

    def test_inherits_from_exception(self) -> None:
        """
        LoaderError deve herdar de Exception.
        """
        assert issubclass(LoaderError, Exception)

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar LoaderError.
        """
        with pytest.raises(LoaderError):
            raise LoaderError("Loader error.")


class TestInvalidLoaderError:
    """
    Testes da exceção InvalidLoaderError.
    """

    def test_inherits_from_loader_error(self) -> None:
        """
        InvalidLoaderError deve herdar de LoaderError.
        """
        assert issubclass(
            InvalidLoaderError,
            LoaderError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar InvalidLoaderError.
        """
        with pytest.raises(InvalidLoaderError):
            raise InvalidLoaderError(
                "Loader cannot be None."
            )


class TestLoaderInitializationError:
    """
    Testes da exceção LoaderInitializationError.
    """

    def test_inherits_from_loader_error(self) -> None:
        """
        LoaderInitializationError deve herdar de LoaderError.
        """
        assert issubclass(
            LoaderInitializationError,
            LoaderError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar LoaderInitializationError.
        """
        with pytest.raises(
            LoaderInitializationError
        ):
            raise LoaderInitializationError(
                "Loader initialization failed."
            )

