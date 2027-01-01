"""
Testes do
EventTranslator.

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
from event_engine.event_translator import (
    EventTranslator,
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
            "Gain"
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


def create_translator() -> EventTranslator:
    """
    Cria um
    translator.
    """

    translator = (
        EventTranslator()
    )

    translator.mapper.clear()

    translator.mapper.add(
        create_rule()
    )

    return (
        translator
    )


def test_translate() -> None:
    """
    Deve gerar
    um evento.
    """

    event = (
        create_translator().translate(
            create_change()
        )
    )

    assert (
        event is not None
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


def test_translate_source() -> None:
    """
    Deve copiar
    origem.
    """

    event = (
        create_translator().translate(
            create_change()
        )
    )

    assert (
        event.source
        == "CH01"
    )


def test_translate_target() -> None:
    """
    Deve copiar
    alvo.
    """

    event = (
        create_translator().translate(
            create_change()
        )
    )

    assert (
        event.target
        == "gain"
    )


def test_translate_old_value() -> None:
    """
    Deve copiar
    valor antigo.
    """

    event = (
        create_translator().translate(
            create_change()
        )
    )

    assert (
        event.old_value
        == 10
    )


def test_translate_new_value() -> None:
    """
    Deve copiar
    valor novo.
    """

    event = (
        create_translator().translate(
            create_change()
        )
    )

    assert (
        event.new_value
        == 15
    )


def test_translate_unknown_change() -> None:
    """
    Deve retornar
    None quando
    não houver
    regra.
    """

    translator = (
        EventTranslator()
    )

    translator.mapper.clear()

    event = (
        translator.translate(
            create_change()
        )
    )

    assert (
        event is None
    )


def test_event_has_changes() -> None:
    """
    Evento deve
    indicar alteração.
    """

    event = (
        create_translator().translate(
            create_change()
        )
    )

    assert (
        event.has_changes
    )


