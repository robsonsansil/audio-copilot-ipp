
"""
Testes do
EventAPI.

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
from event_engine.event_api import (
    EventAPI,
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


def test_create_api() -> None:
    """
    Deve criar a
    API.
    """

    api = (
        EventAPI()
    )

    assert (
        api.events
        == []
    )


def test_process() -> None:
    """
    Deve processar
    alterações.
    """

    api = (
        EventAPI()
    )

    api.engine.mapper.clear()

    api.engine.mapper.add(
        create_rule()
    )

    result = (
        api.process(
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
        len(
            api.events
        )
        == 1
    )


def test_metrics() -> None:
    """
    Deve expor as
    métricas.
    """

    api = (
        EventAPI()
    )

    api.engine.mapper.clear()

    api.engine.mapper.add(
        create_rule()
    )

    api.process(
        [
            create_change()
        ]
    )

    assert (
        api.metrics
        .events_generated
        == 1
    )

    assert (
        api.metrics
        .translations
        == 1
    )

    assert (
        api.metrics
        .pipeline_executions
        == 1
    )


def test_diagnostics() -> None:
    """
    Deve expor os
    diagnósticos.
    """

    api = (
        EventAPI()
    )

    api.engine.mapper.clear()

    api.engine.mapper.add(
        create_rule()
    )

    api.process(
        [
            create_change()
        ]
    )

    assert (
        api.diagnostics
        .is_healthy
    )


def test_clear() -> None:
    """
    Deve limpar a
    API.
    """

    api = (
        EventAPI()
    )

    api.engine.mapper.clear()

    api.engine.mapper.add(
        create_rule()
    )

    api.process(
        [
            create_change()
        ]
    )

    api.clear()

    assert (
        api.events
        == []
    )

    assert (
        api.metrics
        .events_generated
        == 0
    )


def test_reset() -> None:
    """
    Deve reiniciar
    a API.
    """

    api = (
        EventAPI()
    )

    api.engine.mapper.clear()

    api.engine.mapper.add(
        create_rule()
    )

    api.process(
        [
            create_change()
        ]
    )

    api.reset()

    assert (
        api.events
        == []
    )

    assert (
        api.metrics
        .events_generated
        == 0
    )

    assert (
        api.diagnostics
        .is_healthy
    )


