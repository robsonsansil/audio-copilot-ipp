"""
Audio Copilot

M2.10 — Testes Finais

test_audit_flow.py

Valida exclusivamente o fluxo público relacionado à Auditoria
utilizando apenas as APIs oficiais implementadas entre os módulos
M2.3 e M2.9.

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


def test_history_returns_list() -> None:
    """
    history() deve retornar uma lista.
    """
    api = ActionAPI()

    result = api.history()

    assert isinstance(result, list)


def test_history_is_empty_by_default() -> None:
    """
    O histórico deve iniciar vazio.
    """
    api = ActionAPI()

    assert api.history() == []


def test_audit_flow_starts_from_action_api() -> None:
    """
    O fluxo de Auditoria deve iniciar exclusivamente pela Action API.
    """
    api = ActionAPI()

    assert hasattr(api, "execute")
    assert callable(api.execute)

    assert hasattr(api, "history")
    assert callable(api.history)


def test_audit_flow_uses_public_api_only() -> None:
    """
    A Action API não deve expor componentes internos da Auditoria.
    """
    api = ActionAPI()

    forbidden = (
        "audit_engine",
        "audit_manager",
        "audit_repository",
        "save_audit",
        "record_audit",
        "logger",
    )

    for attribute in forbidden:
        assert not hasattr(api, attribute)


def test_repr() -> None:
    """
    Representação oficial da ActionAPI.
    """
    api = ActionAPI()

    assert repr(api) == "ActionAPI()"


