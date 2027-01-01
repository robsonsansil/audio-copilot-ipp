
"""
Testes do
EventBuilder.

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
from event_engine.event_builder import (
    EventBuilder,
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

    context = EventContext(
        change=(
            create_change()
        ),
        rule=(
            create_rule()
        ),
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

    return (
        context
    )


def test_build_event() -> None:
    """
    Deve criar um
    evento.
    """

    builder = (
        EventBuilder()
    )

    event = (
        builder.build(
            create_context()
        )
    )

    assert (
        event.category
        == EventCategory.CHANNEL
    )

    assert (
        event.type
        == EventType.GAIN_CHANGED
    )

    assert (
        event.severity
        == EventSeverity.INFO
    )


def test_copy_source() -> None:
    """
    Deve copiar
    origem.
    """

    builder = (
        EventBuilder()
    )

    event = (
        builder.build(
            create_context()
        )
    )

    assert (
        event.source
        == "CH01"
    )


def test_copy_destination() -> None:
    """
    Deve copiar
    destino.
    """

    builder = (
        EventBuilder()
    )

    event = (
        builder.build(
            create_context()
        )
    )

    assert (
        event.destination
        == "AUX01"
    )


def test_copy_target() -> None:
    """
    Deve copiar
    alvo.
    """

    builder = (
        EventBuilder()
    )

    event = (
        builder.build(
            create_context()
        )
    )

    assert (
        event.target
        == "Gain"
    )


def test_copy_old_value() -> None:
    """
    Deve copiar
    valor antigo.
    """

    builder = (
        EventBuilder()
    )

    event = (
        builder.build(
            create_context()
        )
    )

    assert (
        event.old_value
        == 10
    )


def test_copy_new_value() -> None:
    """
    Deve copiar
    novo valor.
    """

    builder = (
        EventBuilder()
    )

    event = (
        builder.build(
            create_context()
        )
    )

    assert (
        event.new_value
        == 15
    )


def test_event_has_changes() -> None:
    """
    Deve indicar
    alteração.
    """

    builder = (
        EventBuilder()
    )

    event = (
        builder.build(
            create_context()
        )
    )

    assert (
        event.has_changes
    )


