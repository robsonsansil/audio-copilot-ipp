"""
Testes do AssistanceManager.
"""

from live_audio_intelligence.assistances.assistance_manager import (
    AssistanceManager,
)
from live_audio_intelligence.models.assistance_result import (
    AssistanceResult,
)
from live_audio_intelligence.models.context import Context


def create_context() -> Context:
    """
    Cria um contexto utilizado pelos testes.
    """

    return Context(
        context_type="worship",
        confidence=0.95,
    )


def test_create_assistance_manager() -> None:
    """
    Deve criar uma instância de AssistanceManager.
    """

    manager = AssistanceManager()

    assert isinstance(manager, AssistanceManager)


def test_assist_returns_list() -> None:
    """
    Deve retornar uma lista de resultados.
    """

    manager = AssistanceManager()

    result = manager.assist(create_context())

    assert isinstance(result, list)


def test_assist_returns_assistance_results() -> None:
    """
    Todos os itens retornados devem ser AssistanceResult.
    """

    manager = AssistanceManager()

    result = manager.assist(create_context())

    assert len(result) == 13
    assert all(isinstance(item, AssistanceResult) for item in result)


def test_returns_all_assistance_results_successfully() -> None:
    """
    Todas as assistências devem retornar sucesso.
    """

    manager = AssistanceManager()

    result = manager.assist(create_context())

    assert all(item.success for item in result)


def test_contains_expected_assistance_messages() -> None:
    """
    Deve conter o resultado de todas as assistências oficiais.
    """

    manager = AssistanceManager()

    result = manager.assist(create_context())

    messages = {item.message for item in result}

    assert messages == {
        "Smart Unmute recommendation generated.",
        "Smart Mute recommendation generated.",
        "Smart Gain recommendation generated.",
        "Smart HPF recommendation generated.",
        "Smart LPF recommendation generated.",
        "Smart EQ recommendation generated.",
        "Smart Compressor recommendation generated.",
        "Smart Gate recommendation generated.",
        "Smart AUX recommendation generated.",
        "Smart FX recommendation generated.",
        "Smart Routing recommendation generated.",
        "Smart Recovery recommendation generated.",
        "Smart Monitor recommendation generated.",
    }


def test_assistances_property() -> None:
    """
    Deve expor todas as assistências registradas.
    """

    manager = AssistanceManager()

    assert isinstance(manager.assistances, tuple)
    assert len(manager.assistances) == 13


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """

    manager = AssistanceManager()

    assert repr(manager) == "AssistanceManager(assistances=13)"


