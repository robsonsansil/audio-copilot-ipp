"""
Testes do SmartMute.
"""

from live_audio_intelligence.assistances.smart_mute import SmartMute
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


def test_create_smart_mute() -> None:
    """
    Deve criar uma instância de SmartMute.
    """

    assistance = SmartMute()

    assert isinstance(assistance, SmartMute)


def test_assist_returns_assistance_result() -> None:
    """
    Deve retornar um AssistanceResult.
    """

    assistance = SmartMute()

    result = assistance.assist(create_context())

    assert isinstance(result, AssistanceResult)


def test_assist_returns_success() -> None:
    """
    A assistência deve indicar sucesso.
    """

    assistance = SmartMute()

    result = assistance.assist(create_context())

    assert result.success is True


def test_assist_returns_expected_message() -> None:
    """
    Deve retornar a mensagem oficial da assistência.
    """

    assistance = SmartMute()

    result = assistance.assist(create_context())

    assert result.message == "Smart Mute recommendation generated."


def test_metadata_contains_context_information() -> None:
    """
    Deve incluir as informações do contexto no metadata.
    """

    assistance = SmartMute()

    result = assistance.assist(create_context())

    assert result.metadata["context"] == "worship"
    assert result.metadata["confidence"] == 0.95
    assert result.metadata["assistance"] == "SmartMute"


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """

    assistance = SmartMute()

    assert repr(assistance) == "SmartMute()"


