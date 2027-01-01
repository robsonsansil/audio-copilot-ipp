"""
Testes do
EventSubscription.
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
from event_bus.event_subscription import (
    EventSubscription,
)
from event_bus.event_type import (
    EventType,
)


class FakeSubscriber(
    EventSubscriber,
):
    """
    Assinante fake
    para testes.
    """

    def __init__(
        self,
    ) -> None:

        super().__init__(
            name="Fake",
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

        pass


def create_subscription() -> EventSubscription:
    """
    Cria uma
    assinatura.
    """

    return EventSubscription(
        subscriber=(
            FakeSubscriber()
        ),
    )


def test_create_subscription() -> None:
    """
    Deve criar
    assinatura.
    """

    subscription = (
        create_subscription()
    )

    assert (
        subscription.subscriber.name
        == "Fake"
    )


def test_enabled_default() -> None:
    """
    Deve iniciar
    habilitada.
    """

    subscription = (
        create_subscription()
    )

    assert (
        subscription.is_enabled
        is True
    )


def test_disable() -> None:
    """
    Deve
    desabilitar.
    """

    subscription = (
        create_subscription()
    )

    subscription.disable()

    assert (
        subscription.is_enabled
        is False
    )


def test_enable() -> None:
    """
    Deve
    habilitar.
    """

    subscription = (
        create_subscription()
    )

    subscription.disable()

    subscription.enable()

    assert (
        subscription.is_enabled
        is True
    )


def test_empty_category_filter() -> None:
    """
    Sem filtro de
    categoria.
    """

    subscription = (
        create_subscription()
    )

    assert (
        subscription.has_category_filter
        is False
    )


def test_add_category() -> None:
    """
    Deve adicionar
    categoria.
    """

    subscription = (
        create_subscription()
    )

    subscription.add_category(
        EventCategory.CHANNEL
    )

    assert (
        subscription.has_category_filter
        is True
    )

    assert (
        EventCategory.CHANNEL
        in subscription.categories
    )


def test_clear_categories() -> None:
    """
    Deve limpar
    categorias.
    """

    subscription = (
        create_subscription()
    )

    subscription.add_category(
        EventCategory.SYSTEM
    )

    subscription.clear_categories()

    assert (
        subscription.has_category_filter
        is False
    )


def test_empty_type_filter() -> None:
    """
    Sem filtro de
    tipo.
    """

    subscription = (
        create_subscription()
    )

    assert (
        subscription.has_type_filter
        is False
    )


def test_add_type() -> None:
    """
    Deve adicionar
    tipo.
    """

    subscription = (
        create_subscription()
    )

    subscription.add_type(
        EventType.GAIN_CHANGED
    )

    assert (
        subscription.has_type_filter
        is True
    )

    assert (
        EventType.GAIN_CHANGED
        in subscription.types
    )


def test_clear_types() -> None:
    """
    Deve limpar
    tipos.
    """

    subscription = (
        create_subscription()
    )

    subscription.add_type(
        EventType.EVENT_PUBLISHED
    )

    subscription.clear_types()

    assert (
        subscription.has_type_filter
        is False
    )


def test_empty_severity_filter() -> None:
    """
    Sem filtro de
    severidade.
    """

    subscription = (
        create_subscription()
    )

    assert (
        subscription.has_severity_filter
        is False
    )


def test_add_severity() -> None:
    """
    Deve adicionar
    severidade.
    """

    subscription = (
        create_subscription()
    )

    subscription.add_severity(
        EventSeverity.WARNING
    )

    assert (
        subscription.has_severity_filter
        is True
    )

    assert (
        EventSeverity.WARNING
        in subscription.severities
    )


def test_clear_severities() -> None:
    """
    Deve limpar
    severidades.
    """

    subscription = (
        create_subscription()
    )

    subscription.add_severity(
        EventSeverity.ERROR
    )

    subscription.clear_severities()

    assert (
        subscription.has_severity_filter
        is False
    )


def test_multiple_categories() -> None:
    """
    Deve aceitar
    múltiplas
    categorias.
    """

    subscription = (
        create_subscription()
    )

    subscription.add_category(
        EventCategory.SYSTEM
    )

    subscription.add_category(
        EventCategory.CHANNEL
    )

    assert (
        len(
            subscription.categories
        )
        == 2
    )


def test_multiple_types() -> None:
    """
    Deve aceitar
    múltiplos
    tipos.
    """

    subscription = (
        create_subscription()
    )

    subscription.add_type(
        EventType.GAIN_CHANGED
    )

    subscription.add_type(
        EventType.MUTE_CHANGED
    )

    assert (
        len(
            subscription.types
        )
        == 2
    )


def test_multiple_severities() -> None:
    """
    Deve aceitar
    múltiplas
    severidades.
    """

    subscription = (
        create_subscription()
    )

    subscription.add_severity(
        EventSeverity.INFO
    )

    subscription.add_severity(
        EventSeverity.CRITICAL
    )

    assert (
        len(
            subscription.severities
        )
        == 2
    )


