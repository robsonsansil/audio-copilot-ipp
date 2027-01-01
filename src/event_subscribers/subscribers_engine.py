"""
Engine de
assinantes do
Event Bus.

I-100.9
"""

from dataclasses import (
    dataclass,
    field,
)

from event_bus.event import (
    Event,
)
from event_bus.event_subscriber import (
    EventSubscriber,
)
from event_subscribers.subscriber_dispatcher import (
    SubscriberDispatcher,
)
from event_subscribers.subscriber_registry import (
    SubscriberRegistry,
)
from event_subscribers.subscriber_result import (
    SubscriberResult,
)
from event_subscribers.subscriber_statistics import (
    SubscriberStatistics,
)


@dataclass(slots=True)
class SubscribersEngine:
    """
    Gerencia os
    assinantes do
    Event Bus.
    """

    registry: SubscriberRegistry = field(
        default_factory=SubscriberRegistry,
    )

    dispatcher: SubscriberDispatcher = field(
        default_factory=SubscriberDispatcher,
    )

    statistics: SubscriberStatistics = field(
        default_factory=SubscriberStatistics,
    )

    @property
    def total_subscribers(
        self,
    ) -> int:
        """
        Total de
        assinantes.
        """

        return (
            self.registry.total_subscribers
        )

    @property
    def is_empty(
        self,
    ) -> bool:
        """
        Não possui
        assinantes.
        """

        return (
            self.registry.is_empty
        )

    def register(
        self,
        subscriber: EventSubscriber,
    ) -> bool:
        """
        Registra um
        assinante.
        """

        added = (
            self.registry.add(
                subscriber
            )
        )

        if not added:
            return False

        self.statistics.total_subscribers += (
            1
        )

        if (
            subscriber.enabled
        ):
            self.statistics.active_subscribers += (
                1
            )
        else:
            self.statistics.disabled_subscribers += (
                1
            )

        return True

    def unregister(
        self,
        subscriber: EventSubscriber,
    ) -> bool:
        """
        Remove um
        assinante.
        """

        removed = (
            self.registry.remove(
                subscriber
            )
        )

        if not removed:
            return False

        self.statistics.total_subscribers -= (
            1
        )

        if (
            subscriber.enabled
        ):
            self.statistics.active_subscribers -= (
                1
            )
        else:
            self.statistics.disabled_subscribers -= (
                1
            )

        return True

    def publish(
        self,
        event: Event,
    ) -> list[
        SubscriberResult
    ]:
        """
        Publica um
        evento para
        todos os
        assinantes.
        """

        results: list[
            SubscriberResult
        ] = []

        for subscriber in self.registry:

            result = (
                self.dispatcher.dispatch(
                    subscriber,
                    event,
                )
            )

            if result.failed:

                self.statistics.register_failure()

            elif result.ignored:

                self.statistics.register_ignored()

            else:

                self.statistics.register_success()

            results.append(
                result
            )

        return results

    def clear(
        self,
    ) -> None:
        """
        Limpa toda a
        infraestrutura.
        """

        self.registry.clear()

        self.dispatcher.clear()

        self.statistics.reset()

