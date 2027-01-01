"""
Testes do
SubscribersEngine.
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
from event_subscribers.subscribers_engine import (
    SubscribersEngine,
)


class FakeSubscriber(
    EventSubscriber,
):
    """
    Assinante de
    testes.
    """

    def __init__(
        self,
        name: str = "Fake",
    ) -> None:

        super().__init__(
            name=name,
        )

        self.received = (
            0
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

        self.received += 1


class RejectSubscriber(
    EventSubscriber,
):
    """
    Nunca aceita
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

        return


class ErrorSubscriber(
    EventSubscriber,
):
    """
    Sempre gera
    erro.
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
            "Erro."
        )


def create_event() -> Event:
    """
    Cria um evento.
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


def test_create_engine() -> None:
    """
    Deve criar a
    engine.
    """

    engine = (
        SubscribersEngine()
    )

    assert (
        engine.is_empty
        is True
    )


def test_register() -> None:
    """
    Deve registrar
    assinante.
    """

    engine = (
        SubscribersEngine()
    )

    subscriber = (
        FakeSubscriber()
    )

    assert (
        engine.register(
            subscriber
        )
        is True
    )

    assert (
        engine.total_subscribers
        == 1
    )


def test_register_duplicate() -> None:
    """
    Não registra
    duplicado.
    """

    engine = (
        SubscribersEngine()
    )

    subscriber = (
        FakeSubscriber()
    )

    engine.register(
        subscriber
    )

    assert (
        engine.register(
            subscriber
        )
        is False
    )


def test_unregister() -> None:
    """
    Remove
    assinante.
    """

    engine = (
        SubscribersEngine()
    )

    subscriber = (
        FakeSubscriber()
    )

    engine.register(
        subscriber
    )

    assert (
        engine.unregister(
            subscriber
        )
        is True
    )

    assert (
        engine.is_empty
        is True
    )


def test_unregister_unknown() -> None:
    """
    Remove
    inexistente.
    """

    engine = (
        SubscribersEngine()
    )

    assert (
        engine.unregister(
            FakeSubscriber()
        )
        is False
    )


def test_publish_success() -> None:
    """
    Publica com
    sucesso.
    """

    engine = (
        SubscribersEngine()
    )

    subscriber = (
        FakeSubscriber()
    )

    engine.register(
        subscriber
    )

    results = (
        engine.publish(
            create_event()
        )
    )

    assert (
        len(
            results
        )
        == 1
    )

    assert (
        results[0].success
        is True
    )

    assert (
        subscriber.received
        == 1
    )


def test_publish_rejected() -> None:
    """
    Evento
    ignorado.
    """

    engine = (
        SubscribersEngine()
    )

    engine.register(
        RejectSubscriber()
    )

    results = (
        engine.publish(
            create_event()
        )
    )

    assert (
        results[0].message
        == "Evento ignorado."
    )

    assert (
        engine.statistics.ignored_events
        == 1
    )


def test_publish_failure() -> None:
    """
    Deve registrar
    falha.
    """

    engine = (
        SubscribersEngine()
    )

    engine.register(
        ErrorSubscriber()
    )

    results = (
        engine.publish(
            create_event()
        )
    )

    assert (
        results[0].failed
        is True
    )

    assert (
        engine.statistics.failed_deliveries
        == 1
    )


def test_publish_multiple() -> None:
    """
    Publica para
    vários
    assinantes.
    """

    engine = (
        SubscribersEngine()
    )

    first = (
        FakeSubscriber(
            "A"
        )
    )

    second = (
        FakeSubscriber(
            "B"
        )
    )

    engine.register(
        first
    )

    engine.register(
        second
    )

    results = (
        engine.publish(
            create_event()
        )
    )

    assert (
        len(
            results
        )
        == 2
    )

    assert (
        first.received
        == 1
    )

    assert (
        second.received
        == 1
    )


def test_statistics_after_publish() -> None:
    """
    Atualiza as
    estatísticas.
    """

    engine = (
        SubscribersEngine()
    )

    engine.register(
        FakeSubscriber()
    )

    engine.publish(
        create_event()
    )

    assert (
        engine.statistics.total_events
        == 1
    )

    assert (
        engine.statistics.successful_deliveries
        == 1
    )


def test_clear() -> None:
    """
    Limpa toda a
    infraestrutura.
    """

    engine = (
        SubscribersEngine()
    )

    engine.register(
        FakeSubscriber()
    )

    engine.publish(
        create_event()
    )

    engine.clear()

    assert (
        engine.is_empty
        is True
    )

    assert (
        engine.dispatcher.total_dispatches
        == 0
    )

    assert (
        engine.statistics.total_events
        == 0
    )


def test_total_subscribers() -> None:
    """
    Conta os
    assinantes.
    """

    engine = (
        SubscribersEngine()
    )

    engine.register(
        FakeSubscriber()
    )

    engine.register(
        FakeSubscriber(
            "B"
        )
    )

    assert (
        engine.total_subscribers
        == 2
    )


def test_registry_reference() -> None:
    """
    Deve possuir
    registry.
    """

    engine = (
        SubscribersEngine()
    )

    assert (
        engine.registry
        is not None
    )


def test_dispatcher_reference() -> None:
    """
    Deve possuir
    dispatcher.
    """

    engine = (
        SubscribersEngine()
    )

    assert (
        engine.dispatcher
        is not None
    )


def test_statistics_reference() -> None:
    """
    Deve possuir
    statistics.
    """

    engine = (
        SubscribersEngine()
    )

    assert (
        engine.statistics
        is not None
    )


