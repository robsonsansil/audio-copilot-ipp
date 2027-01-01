"""
Audio Copilot

M2.10 — Testes Finais

test_queue_flow.py

Valida exclusivamente o fluxo público relacionado à fila de execução
utilizando apenas as APIs oficiais implementadas entre os módulos
M2.3 e M2.9.

Nenhum teste acessa implementações internas.
"""

from action_engine.api.action_api import ActionAPI


class DummyAction:
    """Action utilizada durante os testes."""
    pass


def test_queue_preserves_action_reference() -> None:
    """
    queue() deve preservar a mesma instância da Action.
    """
    api = ActionAPI()
    action = DummyAction()

    result = api.queue(action)

    assert result is action


def test_cancel_preserves_action_reference() -> None:
    """
    cancel() deve preservar a mesma instância da Action.
    """
    api = ActionAPI()
    action = DummyAction()

    result = api.cancel(action)

    assert result is action


def test_queue_flow_starts_from_action_api() -> None:
    """
    O fluxo da fila deve iniciar exclusivamente pela Action API.
    """
    api = ActionAPI()

    assert hasattr(api, "queue")
    assert callable(api.queue)

    assert hasattr(api, "cancel")
    assert callable(api.cancel)


def test_queue_flow_uses_public_api_only() -> None:
    """
    A Action API não deve expor componentes internos da fila.
    """
    api = ActionAPI()

    forbidden = (
        "queue_manager",
        "enqueue",
        "dequeue",
        "push",
        "pop",
        "priority_queue",
        "execution_queue",
    )

    for attribute in forbidden:
        assert not hasattr(api, attribute)


def test_queue_flow_repr() -> None:
    """
    Representação oficial.
    """
    api = ActionAPI()

    assert repr(api) == "ActionAPI()"


