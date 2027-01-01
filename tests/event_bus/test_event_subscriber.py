"""
Testes do
EventSubscriber.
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


class FakeSubscriber(
    EventSubscriber,
):
    """
    Assinante
    utilizado nos
    testes.
    """

    def __init__(
        self,
    ) -> None:

        super().__init__(
            name="Fake",
        )

        self.handled = (
            False
        )

        self.accept = (
            True
        )

    def accepts(
        self,
        event: Event,
    ) -> bool:

        return (
            self.accept
        )

    def handle(
        self,
        event: Event,
    ) -> None:

        self.handled = (
            True
        )


def create_event() -> Event:

    return Event(
        category=(
            EventCategory.SYSTEM
        ),
        type=(
            EventType.EVENT_PUBLISHED
        ),
    )


def test_create_subscriber() -> None:
    """
    Deve criar
    assinante.
    """

    subscriber = (
        FakeSubscriber()
    )

    assert (
        subscriber.name
        == "Fake"
    )


def test_default_enabled() -> None:
    """
    Deve iniciar
    habilitado.
    """

    subscriber = (
        FakeSubscriber()
    )

    assert (
        subscriber.is_enabled
        is True
    )


def test_disable() -> None:
    """
    Deve
    desabilitar.
    """

    subscriber = (
        FakeSubscriber()
    )

    subscriber.disable()

    assert (
        subscriber.is_enabled
        is False
    )


def test_enable() -> None:
    """
    Deve
    habilitar.
    """

    subscriber = (
        FakeSubscriber()
    )

    subscriber.disable()

    subscriber.enable()

    assert (
        subscriber.is_enabled
        is True
    )


def test_notify_success() -> None:
    """
    Deve processar
    evento.
    """

    subscriber = (
        FakeSubscriber()
    )

    result = (
        subscriber.notify(
            create_event()
        )
    )

    assert (
        result
        is True
    )

    assert (
        subscriber.handled
        is True
    )


def test_notify_disabled() -> None:
    """
    Não deve
    processar
    evento quando
    desabilitado.
    """

    subscriber = (
        FakeSubscriber()
    )

    subscriber.disable()

    result = (
        subscriber.notify(
            create_event()
        )
    )

    assert (
        result
        is False
    )

    assert (
        subscriber.handled
        is False
    )


def test_notify_not_accepted() -> None:
    """
    Não deve
    processar
    evento não
    aceito.
    """

    subscriber = (
        FakeSubscriber()
    )

    subscriber.accept = (
        False
    )

    result = (
        subscriber.notify(
            create_event()
        )
    )

    assert (
        result
        is False
    )

    assert (
        subscriber.handled
        is False
    )


def test_repr() -> None:
    """
    Deve possuir
    representação.
    """

    subscriber = (
        FakeSubscriber()
    )

    text = (
        repr(
            subscriber
        )
    )

    assert (
        "FakeSubscriber"
        in text
    )

    assert (
        "Fake"
        in text
    )


def test_multiple_notifications() -> None:
    """
    Deve aceitar
    múltiplas
    notificações.
    """

    subscriber = (
        FakeSubscriber()
    )

    event = (
        create_event()
    )

    assert (
        subscriber.notify(
            event
        )
        is True
    )

    subscriber.handled = (
        False
    )

    assert (
        subscriber.notify(
            event
        )
        is True
    )

    assert (
        subscriber.handled
        is True
    )


