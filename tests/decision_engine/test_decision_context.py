"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Testes do
DecisionContext.
"""

from audio.mixer import (
    Mixer,
)
from event_bus.event import (
    Event,
)
from event_bus.event_category import (
    EventCategory,
)
from event_bus.event_severity import (
    EventSeverity,
)
from event_bus.event_type import (
    EventType,
)
from decision_engine.models.decision_context import (
    DecisionContext,
)


def create_event() -> Event:
    """
    Cria um evento
    para os testes.
    """

    return Event(
        category=(
            EventCategory.CHANNEL
        ),
        type=(
            EventType.GAIN_CHANGED
        ),
        severity=(
            EventSeverity.INFO
        ),
    )


def test_create_context() -> None:
    """
    Deve criar um
    contexto vazio.
    """

    context = (
        DecisionContext()
    )

    assert (
        context.total_events
        == 0
    )

    assert (
        context.has_events
        is False
    )

    assert (
        context.has_mixer
        is False
    )

    assert (
        context.has_metadata
        is False
    )


def test_add_event() -> None:
    """
    Deve adicionar
    um evento ao
    contexto.
    """

    context = (
        DecisionContext()
    )

    context.add_event(
        create_event()
    )

    assert (
        context.total_events
        == 1
    )

    assert (
        context.has_events
        is True
    )


def test_add_metadata() -> None:
    """
    Deve adicionar
    metadados.
    """

    context = (
        DecisionContext()
    )

    context.add_metadata(
        "frequency",
        4100,
    )

    assert (
        context.has_metadata
        is True
    )

    assert (
        context.get_metadata(
            "frequency"
        )
        == 4100
    )


def test_get_default_metadata() -> None:
    """
    Deve retornar
    valor padrão
    quando a chave
    não existir.
    """

    context = (
        DecisionContext()
    )

    assert (
        context.get_metadata(
            "unknown",
            "default",
        )
        == "default"
    )


def test_set_mixer() -> None:
    """
    Deve armazenar
    uma mesa de
    som.
    """

    context = (
        DecisionContext()
    )

    context.mixer = (
        Mixer()
    )

    assert (
        context.has_mixer
        is True
    )


def test_optional_dependencies() -> None:
    """
    Deve aceitar
    dependências
    opcionais.
    """

    context = (
        DecisionContext()
    )

    context.knowledge = (
        object()
    )

    context.history = (
        object()
    )

    context.graph = (
        object()
    )

    context.learning = (
        object()
    )

    assert (
        context.has_knowledge
        is True
    )

    assert (
        context.has_history
        is True
    )

    assert (
        context.has_graph
        is True
    )

    assert (
        context.has_learning
        is True
    )


def test_clear_context() -> None:
    """
    Deve limpar
    completamente
    o contexto.
    """

    context = (
        DecisionContext()
    )

    context.add_event(
        create_event()
    )

    context.add_metadata(
        "gain",
        -3,
    )

    context.mixer = (
        Mixer()
    )

    context.knowledge = (
        object()
    )

    context.history = (
        object()
    )

    context.graph = (
        object()
    )

    context.learning = (
        object()
    )

    context.clear()

    assert (
        context.total_events
        == 0
    )

    assert (
        context.has_events
        is False
    )

    assert (
        context.has_metadata
        is False
    )

    assert (
        context.has_mixer
        is False
    )

    assert (
        context.has_knowledge
        is False
    )

    assert (
        context.has_history
        is False
    )

    assert (
        context.has_graph
        is False
    )

    assert (
        context.has_learning
        is False
    )