"""
Testes do
SubscriberDispatcher.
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
from event_bus.event_subscriber import (
    EventSubscriber,
)
from event_bus.event_type import (
    EventType,
)
from event_subscribers.subscriber_dispatcher import (
    SubscriberDispatcher,
)


class FakeSubscriber(
    EventSubscriber,
):
    """
    Assinante que
    aceita todos os
    eventos.
    """

    def __init__(
        self,
        name: str = "Fake",
    ) -> None:

        super().__init__(
            name=name,
        )

        self.received = 0

    def accepts(
        self,
        event: Event,
    ) -> bool:

        return True

    def handle(
        self,
        event: Event,
    ) -> None:

        self.received += 1


class RejectSubscriber(
    EventSubscriber,
):
    """
    Rejeita todos os
    eventos.
    """

    def __init__(
        self,
    ) -> None:

        super().__init__(
            name="Reject",
        )

    def accepts(
        self,
        event: Event,
    ) -> bool:

        return False

    def handle(
        self,
        event: Event,
    ) -> None:

        raise RuntimeError(
            "Não deveria executar."
        )


class ErrorSubscriber(
    EventSubscriber,
):
    """
    Gera exceção ao
    processar.
    """

    def __init__(
        self,
    ) -> None:

        super().__init__(
            name="Error",
        )

    def accepts(
        self,
        event: Event,
    ) -> bool:

        return True

    def handle(
        self,
        event: Event,
    ) -> None:

        raise RuntimeError(
            "Falha."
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
    )


def test_create_dispatcher() -> None:
    """
    Deve criar o
    dispatcher.
    """

    dispatcher = (
        SubscriberDispatcher()
    )

    assert (
        dispatcher.total_dispatches
        == 0
    )


def test_dispatch_success() -> None:
    """
    Deve entregar
    evento.
    """

    dispatcher = (
        SubscriberDispatcher()
    )

    subscriber = (
        FakeSubscriber()
    )

    result = (
        dispatcher.dispatch(
            subscriber,
            create_event(),
        )
    )

    assert (
        result.success
        is True
    )

    assert (
        result.ignored
        is False
    )

    assert (
        subscriber.received
        == 1
    )


def test_dispatch_rejected() -> None:
    """
    Deve ignorar
    evento.
    """

    dispatcher = (
        SubscriberDispatcher()
    )

    result = (
        dispatcher.dispatch(
            RejectSubscriber(),
            create_event(),
        )
    )

    assert (
        result.success
        is True
    )

    assert (
        result.ignored
        is True
    )

    assert (
        result.message
        == "Evento ignorado."
    )


def test_dispatch_exception() -> None:
    """
    Deve tratar
    exceção.
    """

    dispatcher = (
        SubscriberDispatcher()
    )

    result = (
        dispatcher.dispatch(
            ErrorSubscriber(),
            create_event(),
        )
    )

    assert (
        result.success
        is False
    )

    assert (
        result.failed
        is True
    )

    assert (
        result.has_exception
        is True
    )


def test_total_dispatches() -> None:
    """
    Conta as
    entregas.
    """

    dispatcher = (
        SubscriberDispatcher()
    )

    dispatcher.dispatch(
        FakeSubscriber(),
        create_event(),
    )

    dispatcher.dispatch(
        FakeSubscriber(),
        create_event(),
    )

    assert (
        dispatcher.total_dispatches
        == 2
    )


def test_total_success() -> None:
    """
    Conta sucessos.
    """

    dispatcher = (
        SubscriberDispatcher()
    )

    dispatcher.dispatch(
        FakeSubscriber(),
        create_event(),
    )

    dispatcher.dispatch(
        RejectSubscriber(),
        create_event(),
    )

    dispatcher.dispatch(
        ErrorSubscriber(),
        create_event(),
    )

    assert (
        dispatcher.total_success
        == 1
    )


def test_total_failures() -> None:
    """
    Conta falhas.
    """

    dispatcher = (
        SubscriberDispatcher()
    )

    dispatcher.dispatch(
        FakeSubscriber(),
        create_event(),
    )

    dispatcher.dispatch(
        ErrorSubscriber(),
        create_event(),
    )

    assert (
        dispatcher.total_failures
        == 1
    )


def test_total_ignored() -> None:
    """
    Conta eventos
    ignorados.
    """

    dispatcher = (
        SubscriberDispatcher()
    )

    dispatcher.dispatch(
        RejectSubscriber(),
        create_event(),
    )

    dispatcher.dispatch(
        RejectSubscriber(),
        create_event(),
    )

    assert (
        dispatcher.total_ignored
        == 2
    )


def test_result_stored() -> None:
    """
    Deve armazenar
    resultado.
    """

    dispatcher = (
        SubscriberDispatcher()
    )

    result = (
        dispatcher.dispatch(
            FakeSubscriber(),
            create_event(),
        )
    )

    assert (
        dispatcher.results[0]
        is result
    )


def test_clear() -> None:
    """
    Deve limpar os
    resultados.
    """

    dispatcher = (
        SubscriberDispatcher()
    )

    dispatcher.dispatch(
        FakeSubscriber(),
        create_event(),
    )

    dispatcher.clear()

    assert (
        dispatcher.total_dispatches
        == 0
    )

    assert (
        len(
            dispatcher.results
        )
        == 0
    )


def test_multiple_dispatches() -> None:
    """
    Deve entregar
    vários eventos.
    """

    dispatcher = (
        SubscriberDispatcher()
    )

    subscriber = (
        FakeSubscriber()
    )

    for _ in range(
        5
    ):

        dispatcher.dispatch(
            subscriber,
            create_event(),
        )

    assert (
        subscriber.received
        == 5
    )

    assert (
        dispatcher.total_dispatches
        == 5
    )


def test_dispatch_completed() -> None:
    """
    Resultado deve
    estar concluído.
    """

    dispatcher = (
        SubscriberDispatcher()
    )

    result = (
        dispatcher.dispatch(
            FakeSubscriber(),
            create_event(),
        )
    )

    assert (
        result.completed
        is True
    )


def test_dispatch_duration() -> None:
    """
    Deve possuir
    duração.
    """

    dispatcher = (
        SubscriberDispatcher()
    )

    result = (
        dispatcher.dispatch(
            FakeSubscriber(),
            create_event(),
        )
    )

    assert (
        result.duration
        is not None
    )


