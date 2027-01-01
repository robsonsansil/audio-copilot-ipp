"""
Testes do
Event.
"""

from event_bus.event import (
    Event,
)
from event_bus.event_category import (
    EventCategory,
)
from event_bus.event_metadata import (
    EventMetadata,
)
from event_bus.event_severity import (
    EventSeverity,
)
from event_bus.event_type import (
    EventType,
)


def create_event() -> Event:
    """
    Cria um
    evento.
    """

    return Event(
        category=EventCategory.CHANNEL,
        type=EventType.GAIN_CHANGED,
    )


def test_create_event() -> None:
    """
    Deve criar
    evento.
    """

    event = (
        create_event()
    )

    assert (
        event.category
        is EventCategory.CHANNEL
    )

    assert (
        event.type
        is EventType.GAIN_CHANGED
    )


def test_default_severity() -> None:
    """
    Severidade
    padrão.
    """

    event = (
        create_event()
    )

    assert (
        event.severity
        is EventSeverity.INFO
    )


def test_generate_id() -> None:
    """
    Deve gerar
    id.
    """

    event = (
        create_event()
    )

    assert (
        isinstance(
            event.id,
            str,
        )
    )

    assert (
        len(
            event.id,
        )
        > 0
    )


def test_generate_timestamp() -> None:
    """
    Deve gerar
    timestamp.
    """

    event = (
        create_event()
    )

    assert (
        event.timestamp
        is not None
    )


def test_has_source_false() -> None:
    """
    Sem origem.
    """

    event = (
        create_event()
    )

    assert (
        event.has_source
        is False
    )


def test_has_source_true() -> None:
    """
    Com origem.
    """

    event = (
        create_event()
    )

    event.source = (
        "CH01"
    )

    assert (
        event.has_source
        is True
    )


def test_has_destination_false() -> None:
    """
    Sem destino.
    """

    event = (
        create_event()
    )

    assert (
        event.has_destination
        is False
    )


def test_has_destination_true() -> None:
    """
    Com destino.
    """

    event = (
        create_event()
    )

    event.destination = (
        "Mixer"
    )

    assert (
        event.has_destination
        is True
    )


def test_has_target_false() -> None:
    """
    Sem alvo.
    """

    event = (
        create_event()
    )

    assert (
        event.has_target
        is False
    )


def test_has_target_true() -> None:
    """
    Com alvo.
    """

    event = (
        create_event()
    )

    event.target = (
        "Gain"
    )

    assert (
        event.has_target
        is True
    )


def test_has_metadata_false() -> None:
    """
    Sem
    metadados.
    """

    event = (
        create_event()
    )

    assert (
        event.has_metadata
        is False
    )


def test_has_metadata_true() -> None:
    """
    Com
    metadados.
    """

    event = (
        create_event()
    )

    event.metadata.add(
        "channel",
        "CH01",
    )

    assert (
        event.has_metadata
        is True
    )


def test_has_changes_false() -> None:
    """
    Sem
    alterações.
    """

    event = (
        create_event()
    )

    event.old_value = (
        10
    )

    event.new_value = (
        10
    )

    assert (
        event.has_changes
        is False
    )


def test_has_changes_true() -> None:
    """
    Com
    alterações.
    """

    event = (
        create_event()
    )

    event.old_value = (
        10
    )

    event.new_value = (
        20
    )

    assert (
        event.has_changes
        is True
    )


def test_is_warning_false() -> None:
    """
    Não deve
    ser alerta.
    """

    event = (
        create_event()
    )

    assert (
        event.is_warning
        is False
    )


def test_is_warning_true() -> None:
    """
    Deve ser
    alerta.
    """

    event = (
        create_event()
    )

    event.severity = (
        EventSeverity.WARNING
    )

    assert (
        event.is_warning
        is True
    )


def test_is_error_false() -> None:
    """
    Não deve
    ser erro.
    """

    event = (
        create_event()
    )

    assert (
        event.is_error
        is False
    )


def test_is_error_true() -> None:
    """
    Deve ser
    erro.
    """

    event = (
        create_event()
    )

    event.severity = (
        EventSeverity.ERROR
    )

    assert (
        event.is_error
        is True
    )


def test_clear_metadata() -> None:
    """
    Deve limpar
    metadados.
    """

    event = (
        create_event()
    )

    event.metadata.add(
        "gain",
        5,
    )

    event.clear_metadata()

    assert (
        event.metadata.is_empty
        is True
    )


def test_clone() -> None:
    """
    Deve criar
    cópia.
    """

    event = (
        create_event()
    )

    event.source = (
        "CH01"
    )

    event.destination = (
        "Mixer"
    )

    event.target = (
        "Gain"
    )

    event.old_value = (
        1
    )

    event.new_value = (
        2
    )

    event.metadata.add(
        "test",
        True,
    )

    clone = (
        event.clone()
    )

    assert (
        clone
        is not event
    )

    assert (
        clone.category
        is event.category
    )

    assert (
        clone.type
        is event.type
    )

    assert (
        clone.source
        == event.source
    )

    assert (
        clone.destination
        == event.destination
    )

    assert (
        clone.target
        == event.target
    )

    assert (
        clone.old_value
        == event.old_value
    )

    assert (
        clone.new_value
        == event.new_value
    )

    assert (
        clone.metadata.values
        == event.metadata.values
    )


def test_clone_metadata_independent() -> None:
    """
    Metadados da
    cópia devem
    ser
    independentes.
    """

    event = (
        create_event()
    )

    event.metadata.add(
        "gain",
        10,
    )

    clone = (
        event.clone()
    )

    clone.metadata.add(
        "mute",
        True,
    )

    assert (
        event.metadata.total
        == 1
    )

    assert (
        clone.metadata.total
        == 2
    )


def test_default_metadata_type() -> None:
    """
    Deve possuir
    EventMetadata.
    """

    event = (
        create_event()
    )

    assert (
        isinstance(
            event.metadata,
            EventMetadata,
        )
    )


