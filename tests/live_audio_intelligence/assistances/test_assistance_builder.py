"""
Testes do AssistanceBuilder.
"""

from live_audio_intelligence.assistances.assistance_builder import (
    AssistanceBuilder,
)
from live_audio_intelligence.models.assistance import Assistance
from live_audio_intelligence.models.context import Context


def create_context() -> Context:
    """
    Cria um contexto utilizado pelos testes.
    """

    return Context(
        context_type="worship",
        confidence=0.95,
    )


def test_create_assistance_builder() -> None:
    """
    Deve criar um AssistanceBuilder.
    """

    builder = AssistanceBuilder()

    assert isinstance(builder, AssistanceBuilder)


def test_build_returns_assistance() -> None:
    """
    Deve retornar um objeto Assistance.
    """

    builder = AssistanceBuilder()

    assistance = builder.build(create_context())

    assert isinstance(assistance, Assistance)


def test_build_sets_name() -> None:
    """
    O nome da assistência deve refletir o contexto.
    """

    builder = AssistanceBuilder()

    assistance = builder.build(create_context())

    assert assistance.name == "worship"


def test_build_is_enabled() -> None:
    """
    A assistência deve nascer habilitada.
    """

    builder = AssistanceBuilder()

    assistance = builder.build(create_context())

    assert assistance.enabled is True


def test_build_stores_context_metadata() -> None:
    """
    Deve armazenar informações do contexto no metadata.
    """

    builder = AssistanceBuilder()

    assistance = builder.build(create_context())

    assert assistance.metadata["context"] == "worship"
    assert assistance.metadata["confidence"] == 0.95


def test_repr() -> None:
    """
    Deve possuir representação textual.
    """

    builder = AssistanceBuilder()

    assert repr(builder) == "AssistanceBuilder()"


