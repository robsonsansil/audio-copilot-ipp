"""
Testes do
SubscriberRegistry.
"""

from event_bus.event import (
    Event,
)
from event_bus.event_category import (
    EventCategory,
)
from event_bus.event_subscriber import (
    EventSubscriber,
)
from event_bus.event_type import (
    EventType,
)
from event_subscribers.subscriber_registry import (
    SubscriberRegistry,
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
        name: str,
    ) -> None:

        super().__init__(
            name=name,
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

        return


def create_subscriber(
    name: str = "Logger",
) -> FakeSubscriber:
    """
    Cria um
    assinante.
    """

    return FakeSubscriber(
        name=name,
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
    )


def test_create_registry() -> None:
    """
    Deve criar um
    registro vazio.
    """

    registry = (
        SubscriberRegistry()
    )

    assert (
        registry.is_empty
        is True
    )

    assert (
        registry.total_subscribers
        == 0
    )


def test_add_subscriber() -> None:
    """
    Deve adicionar
    assinante.
    """

    registry = (
        SubscriberRegistry()
    )

    subscriber = (
        create_subscriber()
    )

    assert (
        registry.add(
            subscriber
        )
        is True
    )

    assert (
        registry.total_subscribers
        == 1
    )


def test_add_duplicate() -> None:
    """
    Não deve
    adicionar duas
    vezes.
    """

    registry = (
        SubscriberRegistry()
    )

    subscriber = (
        create_subscriber()
    )

    registry.add(
        subscriber
    )

    assert (
        registry.add(
            subscriber
        )
        is False
    )

    assert (
        registry.total_subscribers
        == 1
    )


def test_remove_subscriber() -> None:
    """
    Deve remover
    assinante.
    """

    registry = (
        SubscriberRegistry()
    )

    subscriber = (
        create_subscriber()
    )

    registry.add(
        subscriber
    )

    assert (
        registry.remove(
            subscriber
        )
        is True
    )

    assert (
        registry.is_empty
        is True
    )


def test_remove_unknown() -> None:
    """
    Remove
    inexistente.
    """

    registry = (
        SubscriberRegistry()
    )

    assert (
        registry.remove(
            create_subscriber()
        )
        is False
    )


def test_contains() -> None:
    """
    Deve localizar
    assinante.
    """

    registry = (
        SubscriberRegistry()
    )

    subscriber = (
        create_subscriber()
    )

    registry.add(
        subscriber
    )

    assert (
        registry.contains(
            subscriber
        )
        is True
    )


def test_contains_false() -> None:
    """
    Não deve
    localizar.
    """

    registry = (
        SubscriberRegistry()
    )

    assert (
        registry.contains(
            create_subscriber()
        )
        is False
    )


def test_first() -> None:
    """
    Primeiro
    assinante.
    """

    registry = (
        SubscriberRegistry()
    )

    subscriber = (
        create_subscriber(
            "A"
        )
    )

    registry.add(
        subscriber
    )

    assert (
        registry.first
        is subscriber
    )


def test_last() -> None:
    """
    Último
    assinante.
    """

    registry = (
        SubscriberRegistry()
    )

    first = (
        create_subscriber(
            "A"
        )
    )

    last = (
        create_subscriber(
            "B"
        )
    )

    registry.add(
        first
    )

    registry.add(
        last
    )

    assert (
        registry.last
        is last
    )


def test_first_empty() -> None:
    """
    Primeiro de
    lista vazia.
    """

    registry = (
        SubscriberRegistry()
    )

    assert (
        registry.first
        is None
    )


def test_last_empty() -> None:
    """
    Último de lista
    vazia.
    """

    registry = (
        SubscriberRegistry()
    )

    assert (
        registry.last
        is None
    )


def test_to_list() -> None:
    """
    Converte para
    lista.
    """

    registry = (
        SubscriberRegistry()
    )

    registry.add(
        create_subscriber(
            "A"
        )
    )

    registry.add(
        create_subscriber(
            "B"
        )
    )

    subscribers = (
        registry.to_list()
    )

    assert (
        len(
            subscribers
        )
        == 2
    )


def test_len() -> None:
    """
    Deve retornar a
    quantidade.
    """

    registry = (
        SubscriberRegistry()
    )

    registry.add(
        create_subscriber()
    )

    assert (
        len(
            registry
        )
        == 1
    )


def test_iter() -> None:
    """
    Deve permitir
    iteração.
    """

    registry = (
        SubscriberRegistry()
    )

    registry.add(
        create_subscriber(
            "A"
        )
    )

    registry.add(
        create_subscriber(
            "B"
        )
    )

    total = 0

    for _ in registry:

        total += 1

    assert (
        total
        == 2
    )


def test_clear() -> None:
    """
    Deve limpar o
    registro.
    """

    registry = (
        SubscriberRegistry()
    )

    registry.add(
        create_subscriber()
    )

    registry.clear()

    assert (
        registry.is_empty
        is True
    )

    assert (
        registry.total_subscribers
        == 0
    )


