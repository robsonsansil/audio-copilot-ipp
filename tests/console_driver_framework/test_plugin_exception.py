"""
Audio Copilot

I-110.2 — Plugin Exceptions

Testes unitários das exceções oficiais dos Console Driver Plugins.

Nesta etapa (I-110.2), são verificadas apenas as relações de herança
e o comportamento básico das exceções utilizadas pelo contrato dos
plugins.

Autor: Audio Copilot
"""

from __future__ import annotations

import pytest

from src.console_driver_framework.plugin_exception import (
    InvalidPluginError,
    PluginError,
    PluginInitializationError,
)


class TestPluginError:
    """
    Testes da exceção base dos plugins.
    """

    def test_inherits_from_exception(self) -> None:
        """
        PluginError deve herdar de Exception.
        """
        assert issubclass(PluginError, Exception)

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar PluginError.
        """
        with pytest.raises(PluginError):
            raise PluginError("Plugin error.")


class TestInvalidPluginError:
    """
    Testes da exceção InvalidPluginError.
    """

    def test_inherits_from_plugin_error(self) -> None:
        """
        InvalidPluginError deve herdar de PluginError.
        """
        assert issubclass(
            InvalidPluginError,
            PluginError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar InvalidPluginError.
        """
        with pytest.raises(InvalidPluginError):
            raise InvalidPluginError(
                "Plugin cannot be None."
            )


class TestPluginInitializationError:
    """
    Testes da exceção PluginInitializationError.
    """

    def test_inherits_from_plugin_error(self) -> None:
        """
        PluginInitializationError deve herdar de PluginError.
        """
        assert issubclass(
            PluginInitializationError,
            PluginError,
        )

    def test_can_be_raised(self) -> None:
        """
        Deve ser possível lançar PluginInitializationError.
        """
        with pytest.raises(
            PluginInitializationError
        ):
            raise PluginInitializationError(
                "Plugin initialization failed."
            )

