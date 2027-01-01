
"""
Testes do
EventContext.

I-101
"""

from change_detector.change_category import (
    ChangeCategory,
)
from change_detector.change_severity import (
    ChangeSeverity,
)

from state_synchronizer.change_record import (
    ChangeRecord,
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

from event_engine.change_rule import (
    ChangeRule,
)
from event_engine.event_context import (
    EventContext,
)


def create_change() -> ChangeRecord:
    """
    Cria uma
    alteração.
    """

    return ChangeRecord(
        object_type=(
            "channel"
        ),
        object_name=(
            "CH01"
        ),
        property_name=(
            "gain"
        ),
        old_value=(
            10
        ),
        new_value=(
            15
        ),
    )


def create_rule() -> ChangeRule:
    """
    Cria uma
    regra.
    """

    return ChangeRule(
        name=(
            "Channel Low"
        ),
        change_category=(
            ChangeCategory.CHANNEL
        ),
        change_severity=(
            ChangeSeverity.LOW
        ),
        event_category=(
            EventCategory.CHANNEL
        ),
        event_type=(
            EventType.GAIN_CHANGED
        ),
        event_severity=(
            EventSeverity.INFO
        ),
        description=(
            "Mudança de ganho."
        ),
    )


def create_context() -> EventContext:
    """
    Cria um
    contexto.
    """

    return EventContext(
        change=(
            create_change()
        ),
        rule=(
            create_rule()
        ),
    )


def test_create_context() -> None:
    """
    Deve criar um
    contexto.
    """

    context = (
        create_context()
    )

    assert (
        context.change
        is not None
    )

    assert (
        context.rule
        is not None
    )


def test_source() -> None:
    """
    Deve armazenar
    origem.
    """

    context = (
        create_context()
    )

    context.source = (
        "CH01"
    )

    assert (
        context.source
        == "CH01"
    )


def test_destination() -> None:
    """
    Deve armazenar
    destino.
    """

    context = (
        create_context()
    )

    context.destination = (
        "AUX01"
    )

    assert (
        context.destination
        == "AUX01"
    )

    assert (
        context.has_destination
    )


def test_target() -> None:
    """
    Deve armazenar
    alvo.
    """

    context = (
        create_context()
    )

    context.target = (
        "Gain"
    )

    assert (
        context.target
        == "Gain"
    )

    assert (
        context.has_target
    )


def test_empty_destination() -> None:
    """
    Destino deve
    iniciar vazio.
    """

    context = (
        create_context()
    )

    assert (
        not context
        .has_destination
    )


def test_empty_target() -> None:
    """
    Alvo deve
    iniciar vazio.
    """

    context = (
        create_context()
    )

    assert (
        not context
        .has_target
    )


def test_clear() -> None:
    """
    Deve limpar os
    campos extras.
    """

    context = (
        create_context()
    )

    context.source = (
        "CH01"
    )

    context.destination = (
        "AUX01"
    )

    context.target = (
        "Gain"
    )

    context.clear()

    assert (
        context.source
        == ""
    )

    assert (
        context.destination
        == ""
    )

    assert (
        context.target
        == ""
    )


