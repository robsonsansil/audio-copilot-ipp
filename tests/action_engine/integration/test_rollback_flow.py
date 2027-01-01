"""
Audio Copilot

M2.10 — Testes Finais

test_rollback_flow.py

Valida exclusivamente o fluxo público relacionado ao Rollback
utilizando apenas as APIs oficiais implementadas até o M2.9.

Nenhum teste acessa implementações internas.
"""

from action_engine.api.action_api import ActionAPI


class DummyAction:
    """Action utilizada durante os testes."""
    pass


def test_execute_preserves_action_reference() -> None:
    """
    execute() deve preservar a mesma instância da Action.
    """
    api = ActionAPI()
    action = DummyAction()

    result = api.execute(action)

    assert result is action


def test_rollback_preserves_action_reference() -> None:
    """
    rollback() deve preservar a mesma instância da Action.
    """
    api = ActionAPI()
    action = DummyAction()

    result = api.rollback(action)

    assert result is action


def test_rollback_flow_starts_from_action_api() -> None:
    """
    O fluxo de Rollback deve iniciar exclusivamente pela Action API.
    """
    api = ActionAPI()

    assert hasattr(api, "rollback")
    assert callable(api.rollback)


def test_rollback_flow_uses_public_api_only() -> None:
    """
    A Action API não deve expor componentes internos de Rollback.
    """
    api = ActionAPI()

    forbidden = (
        "rollback_manager",
        "rollback_engine",
        "restore",
        "restore_snapshot",
        "undo",
    )

    for attribute in forbidden:
        assert not hasattr(api, attribute)


def test_rollback_flow_repr() -> None:
    """
    Representação oficial.
    """
    api = ActionAPI()

    assert repr(api) == "ActionAPI()"


