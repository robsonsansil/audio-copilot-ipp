"""
Testes do SmartUnmute.
"""

from live_audio_intelligence.assistances.smart_unmute import SmartUnmute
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


def test_create_smart_unmute() -> None:
    """
    Deve criar uma instância de SmartUnmute.
    """

    assistance = SmartUnmute()

    assert isinstance(assistance, SmartUnmute)


def test_assist_returns_assistance_result() -> None:
    """
    Deve retornar um AssistanceResult.
    """

    assistance = SmartUnmute()

    result = assistance.assist(create_context())

    assert isinstance(result, AssistanceResult)


def test_assist_returns_success() -> None:
    """
    A assistência deve indicar sucesso.
    """

    assistance = SmartUnmute()

    result = assistance.assist(create_context())

    assert result.success is True


def test_assist_returns_expected_message() -> None:
    """
    Deve retornar a mensagem oficial da assistência.
    """

    assistance = SmartUnmute()

    result = assistance.assist(create_context())

    assert result.message == "Smart Unmute recommendation generated."


def test_metadata_contains_context_information() -> None:
    """
    Deve incluir as informações do contexto no metadata.
    """

    assistance = SmartUnmute()

    result = assistance.assist(create_context())

    assert result.metadata["context"] == "worship"
    assert result.metadata["confidence"] == 0.95
    assert result.metadata["assistance"] == "SmartUnmute"


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """

    assistance = SmartUnmute()

    assert repr(assistance) == "SmartUnmute()"


