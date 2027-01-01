"""
Testes unitários do módulo action_api.py
M2.8 — Action API
"""

from __future__ import annotations

from action_engine.api.action_api import ActionAPI


class DummyAction:
    """Action fictícia utilizada nos testes."""
    pass


def test_create_action_api() -> None:
    """Valida a criação da ActionAPI."""
    api = ActionAPI()

    assert isinstance(api, ActionAPI)


def test_execute_returns_same_action() -> None:
    """execute() deve preservar a referência da Action."""
    api = ActionAPI()
    action = DummyAction()

    result = api.execute(action)

    assert result is action


def test_preview_returns_same_action() -> None:
    """preview() deve preservar a referência da Action."""
    api = ActionAPI()
    action = DummyAction()

    result = api.preview(action)

    assert result is action


def test_validate_returns_same_action() -> None:
    """validate() deve preservar a referência da Action."""
    api = ActionAPI()
    action = DummyAction()

    result = api.validate(action)

    assert result is action


def test_rollback_returns_same_action() -> None:
    """rollback() deve preservar a referência da Action."""
    api = ActionAPI()
    action = DummyAction()

    result = api.rollback(action)

    assert result is action


def test_queue_returns_same_action() -> None:
    """queue() deve preservar a referência da Action."""
    api = ActionAPI()
    action = DummyAction()

    result = api.queue(action)

    assert result is action


def test_cancel_returns_same_action() -> None:
    """cancel() deve preservar a referência da Action."""
    api = ActionAPI()
    action = DummyAction()

    result = api.cancel(action)

    assert result is action


def test_history_returns_empty_list() -> None:
    """history() deve retornar uma lista vazia por padrão."""
    api = ActionAPI()

    result = api.history()

    assert isinstance(result, list)
    assert result == []


def test_preserve_action_reference() -> None:
    """Todos os métodos devem preservar a mesma instância."""
    api = ActionAPI()
    action = DummyAction()

    assert api.execute(action) is action
    assert api.preview(action) is action
    assert api.validate(action) is action
    assert api.rollback(action) is action
    assert api.queue(action) is action
    assert api.cancel(action) is action


def test_public_methods_exist() -> None:
    """Valida a API pública oficial."""
    api = ActionAPI()

    assert callable(api.execute)
    assert callable(api.preview)
    assert callable(api.validate)
    assert callable(api.rollback)
    assert callable(api.queue)
    assert callable(api.cancel)
    assert callable(api.history)


def test_repr() -> None:
    """Valida repr()."""
    api = ActionAPI()

    assert repr(api) == "ActionAPI()"


