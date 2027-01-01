"""
Audio Copilot

M2.10 — Testes Finais

test_validator_flow.py

Valida exclusivamente o fluxo público relacionado às Validações
utilizando apenas as APIs oficiais implementadas entre os módulos
M2.3 e M2.9.

Nenhum teste acessa implementações internas.
"""

from action_engine.api.action_api import ActionAPI


class DummyAction:
    """Action utilizada durante os testes."""
    pass


def test_validate_preserves_action_reference() -> None:
    """
    validate() deve preservar a mesma instância da Action.
    """
    api = ActionAPI()
    action = DummyAction()

    result = api.validate(action)

    assert result is action


def test_validate_is_public_method() -> None:
    """
    validate() deve fazer parte da API pública.
    """
    api = ActionAPI()

    assert hasattr(api, "validate")
    assert callable(api.validate)


def test_validate_flow_starts_from_action_api() -> None:
    """
    O fluxo de validação deve iniciar exclusivamente pela Action API.
    """
    api = ActionAPI()

    action = DummyAction()

    result = api.validate(action)

    assert result is action


def test_validator_flow_uses_public_api_only() -> None:
    """
    A Action API não deve expor componentes internos de validação.
    """
    api = ActionAPI()

    forbidden = (
        "validator_manager",
        "validator",
        "validators",
        "validation_engine",
        "validate_limits",
        "validate_permissions",
        "validate_conflicts",
    )

    for attribute in forbidden:
        assert not hasattr(api, attribute)


def test_action_reference_is_preserved() -> None:
    """
    A mesma instância da Action deve ser preservada.
    """
    api = ActionAPI()
    action = DummyAction()

    assert api.validate(action) is action


def test_repr() -> None:
    """
    Representação oficial da ActionAPI.
    """
    api = ActionAPI()

    assert repr(api) == "ActionAPI()"


