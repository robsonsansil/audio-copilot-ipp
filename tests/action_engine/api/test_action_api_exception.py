"""
Testes unitários do módulo action_api_exception.py
M2.8 — Action API
"""

from __future__ import annotations

import pytest

from action_engine.api.action_api_exception import ActionAPIError


def test_action_api_error_inherits_exception() -> None:
    """ActionAPIError deve herdar de Exception."""
    assert issubclass(ActionAPIError, Exception)


def test_raise_action_api_error() -> None:
    """Deve ser possível lançar ActionAPIError."""
    with pytest.raises(ActionAPIError):
        raise ActionAPIError("API failure.")


def test_action_api_error_message() -> None:
    """A mensagem deve ser preservada."""
    message = "Action API failed."

    error = ActionAPIError(message)

    assert str(error) == message


def test_repr() -> None:
    """Valida repr()."""
    error = ActionAPIError("Failure")

    assert repr(error) == "ActionAPIError(('Failure',))"


