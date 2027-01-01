
"""
Testes do
EventEngine.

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

from event_engine.change_rule import (
    ChangeRule,
)
from event_engine.event_engine import (
    EventEngine,
)


def create_change() -> ChangeRecord:
    """
    Cria uma
    alteração de
    teste.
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
            "Gain Changed"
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


def test_create_engine() -> None:
    """
    Deve criar o
    engine.
    """

    engine = (
        EventEngine()
    )

    assert (
        engine.total_events
        == 0
    )

    assert (
        not engine.has_events
    )


def test_process_without_events() -> None:
    """
    Não deve gerar
    eventos quando
    não houver
    alterações.
    """

    engine = (
        EventEngine()
    )

    result = (
        engine.process(
            []
        )
    )

    assert (
        result
        == []
    )

    assert (
        engine.total_events
        == 0
    )


def test_process_single_change() -> None:
    """
    Deve gerar um
    evento.
    """

    engine = (
        EventEngine()
    )

    engine.mapper.clear()

    engine.mapper.add(
        create_rule()
    )

    result = (
        engine.process(
            [
                create_change()
            ]
        )
    )

    assert (
        len(
            result
        )
        == 1
    )

    assert (
        engine.has_events
    )

    assert (
        engine.total_events
        == 1
    )


def test_last_event() -> None:
    """
    Deve retornar o
    último evento.
    """

    engine = (
        EventEngine()
    )

    engine.mapper.clear()

    engine.mapper.add(
        create_rule()
    )

    engine.process(
        [
            create_change()
        ]
    )

    event = (
        engine.last_event()
    )

    assert (
        isinstance(
            event,
            Event,
        )
    )


def test_last_event_empty() -> None:
    """
    Não deve
    retornar evento.
    """

    engine = (
        EventEngine()
    )

    assert (
        engine.last_event()
        is None
    )


def test_metrics_updated() -> None:
    """
    Deve atualizar
    métricas.
    """

    engine = (
        EventEngine()
    )

    engine.mapper.clear()

    engine.mapper.add(
        create_rule()
    )

    engine.process(
        [
            create_change()
        ]
    )

    assert (
        engine.metrics
        .events_generated
        == 1
    )

    assert (
        engine.metrics
        .translations
        == 1
    )

    assert (
        engine.metrics
        .pipeline_executions
        == 1
    )


def test_diagnostics_updated() -> None:
    """
    Deve atualizar
    diagnósticos.
    """

    engine = (
        EventEngine()
    )

    engine.mapper.clear()

    engine.mapper.add(
        create_rule()
    )

    engine.process(
        [
            create_change()
        ]
    )

    assert (
        engine.diagnostics
        .is_healthy
    )


def test_clear() -> None:
    """
    Deve limpar o
    engine.
    """

    engine = (
        EventEngine()
    )

    engine.mapper.clear()

    engine.mapper.add(
        create_rule()
    )

    engine.process(
        [
            create_change()
        ]
    )

    engine.clear()

    assert (
        engine.total_events
        == 0
    )

    assert (
        not engine.has_events
    )

    assert (
        engine.metrics
        .events_generated
        == 0
    )


def test_reset() -> None:
    """
    Deve reiniciar
    o engine.
    """

    engine = (
        EventEngine()
    )

    engine.mapper.clear()

    engine.mapper.add(
        create_rule()
    )

    engine.process(
        [
            create_change()
        ]
    )

    engine.reset()

    assert (
        engine.total_events
        == 0
    )

    assert (
        not engine.has_events
    )


