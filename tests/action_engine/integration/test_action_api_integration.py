"""
Audio Copilot

M2.10 — Final Integration Tests

Arquivo:
    test_action_api_integration.py

Objetivo:
    Validar a integração da ActionAPI com os componentes
    públicos do Action Engine.

Todos os testes utilizam exclusivamente a API pública,
preservando o desacoplamento arquitetural definido no M2.
"""

from action_engine.api.action_api import ActionAPI


class DummyAction:
    """Action utilizada para os testes de integração."""
    pass


def test_action_api_creation() -> None:
    """Valida a criação da ActionAPI."""
    api = ActionAPI()

    assert api is not None


def test_execute_integration() -> None:
    """Valida execute()."""
    api = ActionAPI()
    action = DummyAction()

    result = api.execute(action)

    assert result is action


def test_preview_integration() -> None:
    """Valida preview()."""
    api = ActionAPI()
    action = DummyAction()

    result = api.preview(action)

    assert result is action


def test_validate_integration() -> None:
    """Valida validate()."""
    api = ActionAPI()
    action = DummyAction()

    result = api.validate(action)

    assert result is action


def test_rollback_integration() -> None:
    """Valida rollback()."""
    api = ActionAPI()
    action = DummyAction()

    result = api.rollback(action)

    assert result is action


def test_queue_integration() -> None:
    """Valida queue()."""
    api = ActionAPI()
    action = DummyAction()

    result = api.queue(action)

    assert result is action


def test_cancel_integration() -> None:
    """Valida cancel()."""
    api = ActionAPI()
    action = DummyAction()

    result = api.cancel(action)

    assert result is action


def test_history_integration() -> None:
    """Valida history()."""
    api = ActionAPI()

    history = api.history()

    assert isinstance(history, list)
    assert history == []


def test_action_reference_is_preserved() -> None:
    """Todas as chamadas devem preservar a mesma Action."""
    api = ActionAPI()
    action = DummyAction()

    assert api.execute(action) is action
    assert api.preview(action) is action
    assert api.validate(action) is action
    assert api.rollback(action) is action
    assert api.queue(action) is action
    assert api.cancel(action) is action


def test_public_api_contract() -> None:
    """Valida a interface pública oficial."""
    api = ActionAPI()

    methods = (
        "execute",
        "preview",
        "validate",
        "rollback",
        "queue",
        "cancel",
        "history",
    )

    for method in methods:
        assert hasattr(api, method)
        assert callable(getattr(api, method))


def test_repr() -> None:
    """Valida repr()."""
    api = ActionAPI()

    assert repr(api) == "ActionAPI()"


