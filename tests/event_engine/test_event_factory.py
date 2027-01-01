"""
Testes do
EventFactory.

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
from event_engine.event_factory import (
    EventFactory,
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


def test_create_event() -> None:
    """
    Deve criar um
    evento.
    """

    factory = (
        EventFactory()
    )

    event = (
        factory.create(
            create_rule(),
            create_change(),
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

    factory = (
        EventFactory()
    )

    event = (
        factory.create(
            create_rule(),
            create_change(),
        )
    )

    assert (
        event.source
        == "CH01"
    )


def test_copy_target() -> None:
    """
    Deve copiar
    alvo.
    """

    factory = (
        EventFactory()
    )

    event = (
        factory.create(
            create_rule(),
            create_change(),
        )
    )

    assert (
        event.target
        == "gain"
    )


def test_copy_old_value() -> None:
    """
    Deve copiar
    valor antigo.
    """

    factory = (
        EventFactory()
    )

    event = (
        factory.create(
            create_rule(),
            create_change(),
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

    factory = (
        EventFactory()
    )

    event = (
        factory.create(
            create_rule(),
            create_change(),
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

    factory = (
        EventFactory()
    )

    event = (
        factory.create(
            create_rule(),
            create_change(),
        )
    )

    assert (
        event.has_changes
    )


