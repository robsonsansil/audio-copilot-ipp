"""
Testes do
SubscriberContext.
"""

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
from event_subscribers.subscriber_context import (
    SubscriberContext,
)
from event_subscribers.subscriber_status import (
    SubscriberStatus,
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
        source="Console",
        destination="Logger",
    )


def test_create_context() -> None:
    """
    Deve criar um
    contexto.
    """

    context = (
        SubscriberContext(
            subscriber="Logger",
            event=create_event(),
        )
    )

    assert (
        context.subscriber
        == "Logger"
    )

    assert (
        context.status
        is SubscriberStatus.ACTIVE
    )

    assert (
        context.attempts
        == 0
    )


def test_has_error_default() -> None:
    """
    Inicialmente não
    possui erro.
    """

    context = (
        SubscriberContext(
            subscriber="Logger",
            event=create_event(),
        )
    )

    assert (
        context.has_error
        is False
    )


def test_can_execute_default() -> None:
    """
    Deve permitir
    execução.
    """

    context = (
        SubscriberContext(
            subscriber="Logger",
            event=create_event(),
        )
    )

    assert (
        context.can_execute
        is True
    )


def test_remaining_attempts_default() -> None:
    """
    Tentativas
    restantes.
    """

    context = (
        SubscriberContext(
            subscriber="Logger",
            event=create_event(),
        )
    )

    assert (
        context.remaining_attempts
        == 3
    )


def test_exhausted_default() -> None:
    """
    Não deve estar
    esgotado.
    """

    context = (
        SubscriberContext(
            subscriber="Logger",
            event=create_event(),
        )
    )

    assert (
        context.exhausted
        is False
    )


def test_register_attempt() -> None:
    """
    Deve registrar
    tentativa.
    """

    context = (
        SubscriberContext(
            subscriber="Logger",
            event=create_event(),
        )
    )

    context.register_attempt()

    assert (
        context.attempts
        == 1
    )

    assert (
        context.last_execution
        is not None
    )


def test_remaining_attempts_after_attempt() -> None:
    """
    Atualiza
    tentativas
    restantes.
    """

    context = (
        SubscriberContext(
            subscriber="Logger",
            event=create_event(),
        )
    )

    context.register_attempt()

    assert (
        context.remaining_attempts
        == 2
    )


def test_exhausted_after_attempts() -> None:
    """
    Deve indicar
    esgotamento.
    """

    context = (
        SubscriberContext(
            subscriber="Logger",
            event=create_event(),
        )
    )

    context.register_attempt()
    context.register_attempt()
    context.register_attempt()

    assert (
        context.exhausted
        is True
    )


def test_can_execute_after_exhausted() -> None:
    """
    Não deve permitir
    execução após
    esgotar.
    """

    context = (
        SubscriberContext(
            subscriber="Logger",
            event=create_event(),
        )
    )

    context.register_attempt()
    context.register_attempt()
    context.register_attempt()

    assert (
        context.can_execute
        is False
    )


def test_register_error() -> None:
    """
    Deve registrar
    erro.
    """

    context = (
        SubscriberContext(
            subscriber="Logger",
            event=create_event(),
        )
    )

    context.register_error(
        "Falha"
    )

    assert (
        context.has_error
        is True
    )

    assert (
        context.last_error
        == "Falha"
    )

    assert (
        context.status
        is SubscriberStatus.FAILED
    )


def test_clear_error() -> None:
    """
    Deve limpar
    erro.
    """

    context = (
        SubscriberContext(
            subscriber="Logger",
            event=create_event(),
        )
    )

    context.register_error(
        "Erro"
    )

    context.clear_error()

    assert (
        context.has_error
        is False
    )

    assert (
        context.status
        is SubscriberStatus.ACTIVE
    )


def test_reset() -> None:
    """
    Deve reiniciar
    contexto.
    """

    context = (
        SubscriberContext(
            subscriber="Logger",
            event=create_event(),
        )
    )

    context.register_attempt()

    context.register_error(
        "Erro"
    )

    context.reset()

    assert (
        context.attempts
        == 0
    )

    assert (
        context.has_error
        is False
    )

    assert (
        context.status
        is SubscriberStatus.ACTIVE
    )

    assert (
        context.last_execution
        is None
    )


def test_created_at() -> None:
    """
    Deve possuir
    data de
    criação.
    """

    context = (
        SubscriberContext(
            subscriber="Logger",
            event=create_event(),
        )
    )

    assert (
        context.created_at
        is not None
    )


def test_last_execution_default() -> None:
    """
    Inicialmente não
    possui última
    execução.
    """

    context = (
        SubscriberContext(
            subscriber="Logger",
            event=create_event(),
        )
    )

    assert (
        context.last_execution
        is None
    )


def test_event_reference() -> None:
    """
    Deve manter
    referência do
    evento.
    """

    event = (
        create_event()
    )

    context = (
        SubscriberContext(
            subscriber="Logger",
            event=event,
        )
    )

    assert (
        context.event
        is event
    )


