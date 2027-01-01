"""
Testes do SmartEQ.
"""

from live_audio_intelligence.assistances.smart_eq import SmartEQ
from live_audio_intelligence.models.assistance_result import AssistanceResult
from live_audio_intelligence.models.context import Context


def create_context() -> Context:
    """
    Cria um contexto utilizado pelos testes.
    """

    return Context(
        context_type="worship",
        confidence=0.95,
    )


def test_create_smart_eq() -> None:
    """
    Deve criar uma instância de SmartEQ.
    """

    assistance = SmartEQ()

    assert isinstance(assistance, SmartEQ)


def test_assist_returns_assistance_result() -> None:
    """
    Deve retornar um AssistanceResult.
    """

    assistance = SmartEQ()

    result = assistance.assist(create_context())

    assert isinstance(result, AssistanceResult)


def test_assist_returns_success() -> None:
    """
    A assistência deve indicar sucesso.
    """

    assistance = SmartEQ()

    result = assistance.assist(create_context())

    assert result.success is True


def test_assist_returns_expected_message() -> None:
    """
    Deve retornar a mensagem oficial da assistência.
    """

    assistance = SmartEQ()

    result = assistance.assist(create_context())

    assert result.message == "Smart EQ recommendation generated."


def test_metadata_contains_context_information() -> None:
    """
    Deve incluir as informações do contexto no metadata.
    """

    assistance = SmartEQ()

    result = assistance.assist(create_context())

    assert result.metadata["context"] == "worship"
    assert result.metadata["confidence"] == 0.95
    assert result.metadata["assistance"] == "SmartEQ"


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """

    assistance = SmartEQ()

    assert repr(assistance) == "SmartEQ()"


