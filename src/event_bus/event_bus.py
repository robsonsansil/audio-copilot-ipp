"""
Event Bus do
Audio Copilot.

I-100.8
"""

from event_bus.event import (
    Event,
)
from event_bus.event_filter import (
    EventFilter,
)
from event_bus.event_queue import (
    EventQueue,
)
from event_bus.event_subscriber import (
    EventSubscriber,
)
from event_bus.event_subscription import (
    EventSubscription,
)


class EventBus:
    """
    Infraestrutura de
    Publish /
    Subscribe.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa o
        Event Bus.
        """

        self.queue = (
            EventQueue()
        )

        self.subscriptions: list[
            EventSubscription
        ] = []

        self.history: list[
            Event
        ] = []

    @property
    def total_subscribers(
        self,
    ) -> int:
        """
        Total de
        assinantes.
        """

        return len(
            self.subscriptions
        )

    @property
    def total_events(
        self,
    ) -> int:
        """
        Eventos já
        publicados.
        """

        return len(
            self.history
        )

    @property
    def pending_events(
        self,
    ) -> int:
        """
        Eventos na
        fila.
        """

        return self.queue.size

    def subscribe(
        self,
        subscriber: EventSubscriber,
    ) -> EventSubscription:
        """
        Registra um
        assinante.
        """

        subscription = (
            EventSubscription(
                subscriber=subscriber,
            )
        )

        self.subscriptions.append(
            subscription
        )

        return subscription

    def unsubscribe(
        self,
        subscriber: EventSubscriber,
    ) -> bool:
        """
        Remove um
        assinante.
        """

        for subscription in (
            self.subscriptions.copy()
        ):
            if (
                subscription.subscriber
                is subscriber
            ):
                self.subscriptions.remove(
                    subscription
                )

                return True

        return False

    def publish(
        self,
        event: Event,
    ) -> None:
        """
        Publica um
        evento.
        """

        self.queue.push(
            event
        )

        self.history.append(
            event
        )

    def process(
        self,
    ) -> int:
        """
        Processa todos
        os eventos da
        fila.

        Retorna a
        quantidade de
        entregas.
        """

        delivered = (
            0
        )

        while (
            not self.queue.is_empty
        ):
            event = (
                self.queue.pop()
            )

            if (
                event is None
            ):
                continue

            for subscription in (
                self.subscriptions
            ):

                if (
                    not subscription.is_enabled
                ):
                    continue

                if (
                    subscription.has_category_filter
                    and event.category
                    not in subscription.categories
                ):
                    continue

                if (
                    subscription.has_type_filter
                    and event.type
                    not in subscription.types
                ):
                    continue

                if (
                    subscription.has_severity_filter
                    and event.severity
                    not in subscription.severities
                ):
                    continue

                if (
                    subscription.subscriber.notify(
                        event
                    )
                ):
                    delivered += (
                        1
                    )

        return delivered

    def publish_and_process(
        self,
        event: Event,
    ) -> int:
        """
        Publica e
        processa
        imediatamente.
        """

        self.publish(
            event
        )

        return self.process()

    def clear_history(
        self,
    ) -> None:
        """
        Limpa o
        histórico.
        """

        self.history.clear()

    def clear_queue(
        self,
    ) -> None:
        """
        Limpa a fila.
        """

        self.queue.clear()

    def clear_subscribers(
        self,
    ) -> None:
        """
        Remove todos os
        assinantes.
        """

        self.subscriptions.clear()

    def clear(
        self,
    ) -> None:
        """
        Reinicializa o
        Event Bus.
        """

        self.clear_queue()
        self.clear_history()
        self.clear_subscribers()

    def find(
        self,
        event_filter: EventFilter,
    ) -> list[
        Event
    ]:
        """
        Busca eventos
        no histórico.
        """

        return [
            event
            for event in self.history
            if event_filter.matches(
                event
            )
        ]

