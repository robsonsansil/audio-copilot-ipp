"""
Testes do
EventBus.
"""

from event_bus.event import (
    Event,
)
from event_bus.event_bus import (
    EventBus,
)
from event_bus.event_category import (
    EventCategory,
)
from event_bus.event_filter import (
    EventFilter,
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


class FakeSubscriber(
    EventSubscriber,
):
    """
    Assinante para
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

        self.received += (
            1
        )


def create_event() -> Event:
    """
    Cria um evento
    para testes.
    """

    return Event(
        category=(
            EventCategory.CHANNEL
        ),
        type=(
            EventType.GAIN_CHANGED
        ),
        severity=(
            EventSeverity.INFO
        ),
        source="CH01",
        destination="Mixer",
        target="Gain",
        old_value=0,
        new_value=5,
    )


def test_create_bus() -> None:
    """
    Deve criar
    EventBus.
    """

    bus = (
        EventBus()
    )

    assert (
        bus.total_subscribers
        == 0
    )

    assert (
        bus.total_events
        == 0
    )

    assert (
        bus.pending_events
        == 0
    )


def test_subscribe() -> None:
    """
    Deve registrar
    assinante.
    """

    bus = (
        EventBus()
    )

    subscriber = (
        FakeSubscriber()
    )

    subscription = (
        bus.subscribe(
            subscriber
        )
    )

    assert (
        subscription.subscriber
        is subscriber
    )

    assert (
        bus.total_subscribers
        == 1
    )


def test_unsubscribe() -> None:
    """
    Deve remover
    assinante.
    """

    bus = (
        EventBus()
    )

    subscriber = (
        FakeSubscriber()
    )

    bus.subscribe(
        subscriber
    )

    assert (
        bus.unsubscribe(
            subscriber
        )
        is True
    )

    assert (
        bus.total_subscribers
        == 0
    )


def test_unsubscribe_unknown() -> None:
    """
    Remove
    inexistente.
    """

    bus = (
        EventBus()
    )

    assert (
        bus.unsubscribe(
            FakeSubscriber()
        )
        is False
    )


def test_publish() -> None:
    """
    Deve publicar
    evento.
    """

    bus = (
        EventBus()
    )

    bus.publish(
        create_event()
    )

    assert (
        bus.pending_events
        == 1
    )

    assert (
        bus.total_events
        == 1
    )


def test_process() -> None:
    """
    Deve processar
    evento.
    """

    bus = (
        EventBus()
    )

    subscriber = (
        FakeSubscriber()
    )

    bus.subscribe(
        subscriber
    )

    bus.publish(
        create_event()
    )

    delivered = (
        bus.process()
    )

    assert (
        delivered
        == 1
    )

    assert (
        subscriber.received
        == 1
    )

    assert (
        bus.pending_events
        == 0
    )


def test_publish_and_process() -> None:
    """
    Deve publicar
    e processar.
    """

    bus = (
        EventBus()
    )

    subscriber = (
        FakeSubscriber()
    )

    bus.subscribe(
        subscriber
    )

    delivered = (
        bus.publish_and_process(
            create_event()
        )
    )

    assert (
        delivered
        == 1
    )

    assert (
        subscriber.received
        == 1
    )


def test_category_filter() -> None:
    """
    Deve respeitar
    filtro de
    categoria.
    """

    bus = (
        EventBus()
    )

    subscriber = (
        FakeSubscriber()
    )

    subscription = (
        bus.subscribe(
            subscriber
        )
    )

    subscription.add_category(
        EventCategory.SYSTEM
    )

    bus.publish(
        create_event()
    )

    delivered = (
        bus.process()
    )

    assert (
        delivered
        == 0
    )

    assert (
        subscriber.received
        == 0
    )


def test_type_filter() -> None:
    """
    Deve respeitar
    filtro de tipo.
    """

    bus = (
        EventBus()
    )

    subscriber = (
        FakeSubscriber()
    )

    subscription = (
        bus.subscribe(
            subscriber
        )
    )

    subscription.add_type(
        EventType.MUTE_CHANGED
    )

    bus.publish(
        create_event()
    )

    assert (
        bus.process()
        == 0
    )


def test_severity_filter() -> None:
    """
    Deve respeitar
    filtro de
    severidade.
    """

    bus = (
        EventBus()
    )

    subscriber = (
        FakeSubscriber()
    )

    subscription = (
        bus.subscribe(
            subscriber
        )
    )

    subscription.add_severity(
        EventSeverity.ERROR
    )

    bus.publish(
        create_event()
    )

    assert (
        bus.process()
        == 0
    )


def test_disabled_subscription() -> None:
    """
    Assinatura
    desabilitada.
    """

    bus = (
        EventBus()
    )

    subscriber = (
        FakeSubscriber()
    )

    subscription = (
        bus.subscribe(
            subscriber
        )
    )

    subscription.disable()

    bus.publish(
        create_event()
    )

    assert (
        bus.process()
        == 0
    )


def test_multiple_subscribers() -> None:
    """
    Deve entregar
    para todos.
    """

    bus = (
        EventBus()
    )

    s1 = (
        FakeSubscriber(
            "A"
        )
    )

    s2 = (
        FakeSubscriber(
            "B"
        )
    )

    bus.subscribe(
        s1
    )

    bus.subscribe(
        s2
    )

    bus.publish(
        create_event()
    )

    assert (
        bus.process()
        == 2
    )

    assert (
        s1.received
        == 1
    )

    assert (
        s2.received
        == 1
    )


def test_find() -> None:
    """
    Deve localizar
    eventos.
    """

    bus = (
        EventBus()
    )

    event = (
        create_event()
    )

    bus.publish(
        event
    )

    event_filter = (
        EventFilter()
    )

    event_filter.add_category(
        EventCategory.CHANNEL
    )

    result = (
        bus.find(
            event_filter
        )
    )

    assert (
        len(
            result
        )
        == 1
    )

    assert (
        result[0]
        is event
    )


def test_clear_history() -> None:
    """
    Deve limpar
    histórico.
    """

    bus = (
        EventBus()
    )

    bus.publish(
        create_event()
    )

    bus.clear_history()

    assert (
        bus.total_events
        == 0
    )


def test_clear_queue() -> None:
    """
    Deve limpar
    fila.
    """

    bus = (
        EventBus()
    )

    bus.publish(
        create_event()
    )

    bus.clear_queue()

    assert (
        bus.pending_events
        == 0
    )


def test_clear_subscribers() -> None:
    """
    Deve remover
    assinantes.
    """

    bus = (
        EventBus()
    )

    bus.subscribe(
        FakeSubscriber()
    )

    bus.clear_subscribers()

    assert (
        bus.total_subscribers
        == 0
    )


def test_clear() -> None:
    """
    Deve limpar
    completamente
    o EventBus.
    """

    bus = (
        EventBus()
    )

    bus.subscribe(
        FakeSubscriber()
    )

    bus.publish(
        create_event()
    )

    bus.clear()

    assert (
        bus.total_subscribers
        == 0
    )

    assert (
        bus.total_events
        == 0
    )

    assert (
        bus.pending_events
        == 0
    )


