"""
Testes do
SubscriberResult.
"""

from time import (
    sleep,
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
from event_subscribers.subscriber_result import (
    SubscriberResult,
)


def create_event() -> Event:
    """
    Cria um evento
    para testes.
    """

    return Event(
        category=(
            EventCategory.SYSTEM
        ),
        type=(
            EventType.EVENT_PUBLISHED
        ),
        severity=(
            EventSeverity.INFO
        ),
        source="Source",
        destination="Destination",
    )


def test_create_result() -> None:
    """
    Deve criar um
    resultado.
    """

    result = (
        SubscriberResult(
            subscriber="Logger",
            event=create_event(),
        )
    )

    assert (
        result.subscriber
        == "Logger"
    )

    assert (
        result.success
        is True
    )

    assert (
        result.completed
        is False
    )


def test_default_message() -> None:
    """
    Mensagem padrão.
    """

    result = (
        SubscriberResult(
            subscriber="Logger",
            event=create_event(),
        )
    )

    assert (
        result.message
        == ""
    )

    assert (
        result.has_message
        is False
    )


def test_default_exception() -> None:
    """
    Exceção padrão.
    """

    result = (
        SubscriberResult(
            subscriber="Logger",
            event=create_event(),
        )
    )

    assert (
        result.exception
        == ""
    )

    assert (
        result.has_exception
        is False
    )


def test_finish_success() -> None:
    """
    Finaliza com
    sucesso.
    """

    result = (
        SubscriberResult(
            subscriber="Logger",
            event=create_event(),
        )
    )

    result.finish()

    assert (
        result.success
        is True
    )

    assert (
        result.completed
        is True
    )


def test_finish_failure() -> None:
    """
    Finaliza com
    falha.
    """

    result = (
        SubscriberResult(
            subscriber="Logger",
            event=create_event(),
        )
    )

    result.finish(
        success=False,
    )

    assert (
        result.failed
        is True
    )


def test_finish_message() -> None:
    """
    Finaliza com
    mensagem.
    """

    result = (
        SubscriberResult(
            subscriber="Logger",
            event=create_event(),
        )
    )

    result.finish(
        message="OK",
    )

    assert (
        result.message
        == "OK"
    )

    assert (
        result.has_message
        is True
    )


def test_finish_exception() -> None:
    """
    Finaliza com
    exceção.
    """

    result = (
        SubscriberResult(
            subscriber="Logger",
            event=create_event(),
        )
    )

    result.finish(
        success=False,
        exception="Erro",
    )

    assert (
        result.exception
        == "Erro"
    )

    assert (
        result.has_exception
        is True
    )


def test_duration_before_finish() -> None:
    """
    Duração antes da
    conclusão.
    """

    result = (
        SubscriberResult(
            subscriber="Logger",
            event=create_event(),
        )
    )

    assert (
        result.duration
        is None
    )


def test_duration_after_finish() -> None:
    """
    Calcula a
    duração.
    """

    result = (
        SubscriberResult(
            subscriber="Logger",
            event=create_event(),
        )
    )

    sleep(
        0.01
    )

    result.finish()

    assert (
        result.duration
        is not None
    )

    assert (
        result.duration
        >= 0
    )


def test_completed_property() -> None:
    """
    Verifica
    conclusão.
    """

    result = (
        SubscriberResult(
            subscriber="Logger",
            event=create_event(),
        )
    )

    assert (
        result.completed
        is False
    )

    result.finish()

    assert (
        result.completed
        is True
    )


def test_failed_property() -> None:
    """
    Verifica falha.
    """

    result = (
        SubscriberResult(
            subscriber="Logger",
            event=create_event(),
        )
    )

    assert (
        result.failed
        is False
    )

    result.finish(
        success=False,
    )

    assert (
        result.failed
        is True
    )


def test_event_reference() -> None:
    """
    Mantém
    referência do
    evento.
    """

    event = (
        create_event()
    )

    result = (
        SubscriberResult(
            subscriber="Logger",
            event=event,
        )
    )

    assert (
        result.event
        is event
    )


def test_started_at_created() -> None:
    """
    Deve possuir
    horário inicial.
    """

    result = (
        SubscriberResult(
            subscriber="Logger",
            event=create_event(),
        )
    )

    assert (
        result.started_at
        is not None
    )


def test_finished_at_created() -> None:
    """
    Inicialmente não
    possui horário
    final.
    """

    result = (
        SubscriberResult(
            subscriber="Logger",
            event=create_event(),
        )
    )

    assert (
        result.finished_at
        is None
    )


def test_finished_at_after_finish() -> None:
    """
    Define horário
    final.
    """

    result = (
        SubscriberResult(
            subscriber="Logger",
            event=create_event(),
        )
    )

    result.finish()

    assert (
        result.finished_at
        is not None
    )


