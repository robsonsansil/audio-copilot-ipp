"""
Audio Copilot

M2.10 — Testes Finais

test_snapshot_flow.py

Valida exclusivamente o fluxo público relacionado ao Snapshot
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


def test_preview_does_not_modify_action() -> None:
    """
    preview() deve preservar a Action e não executar alterações.
    """
    api = ActionAPI()
    action = DummyAction()

    result = api.preview(action)

    assert result is action


def test_snapshot_flow_starts_from_action_api() -> None:
    """
    O fluxo de Snapshot deve iniciar exclusivamente pela Action API.
    """
    api = ActionAPI()

    assert hasattr(api, "execute")
    assert callable(api.execute)


def test_snapshot_flow_uses_public_api_only() -> None:
    """
    A Action API não deve expor componentes internos.
    """
    api = ActionAPI()

    forbidden = (
        "snapshot_manager",
        "snapshot",
        "create_snapshot",
        "restore_snapshot",
        "confirm_snapshot",
        "discard_snapshot",
    )

    for attribute in forbidden:
        assert not hasattr(api, attribute)


def test_snapshot_flow_repr() -> None:
    """
    Representação oficial.
    """
    api = ActionAPI()

    assert repr(api) == "ActionAPI()"


