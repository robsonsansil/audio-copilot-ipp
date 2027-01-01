"""
Despachante de
eventos para
assinantes.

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
from event_subscribers.subscriber_context import (
    SubscriberContext,
)
from event_subscribers.subscriber_result import (
    SubscriberResult,
)


@dataclass(slots=True)
class SubscriberDispatcher:
    """
    Responsável por
    entregar um
    evento para um
    assinante de
    forma isolada.
    """

    results: list[
        SubscriberResult
    ] = field(
        default_factory=list,
    )

    @property
    def total_dispatches(
        self,
    ) -> int:
        """
        Total de
        entregas.
        """

        return len(
            self.results
        )

    @property
    def total_success(
        self,
    ) -> int:
        """
        Entregas com
        sucesso.
        """

        return sum(
            1
            for result
            in self.results
            if (
                result.success
                and not result.ignored
            )
        )

    @property
    def total_failures(
        self,
    ) -> int:
        """
        Entregas com
        falha.
        """

        return sum(
            1
            for result
            in self.results
            if result.failed
        )

    @property
    def total_ignored(
        self,
    ) -> int:
        """
        Eventos
        ignorados.
        """

        return sum(
            1
            for result
            in self.results
            if result.ignored
        )

    def dispatch(
        self,
        subscriber: EventSubscriber,
        event: Event,
    ) -> SubscriberResult:
        """
        Entrega um
        evento para
        um assinante.
        """

        context = (
            SubscriberContext(
                subscriber=(
                    subscriber.name
                ),
                event=event,
            )
        )

        result = (
            SubscriberResult(
                subscriber=(
                    subscriber.name
                ),
                event=event,
            )
        )

        try:

            if (
                not context.can_execute
            ):

                result.finish(
                    success=False,
                    message=(
                        "Subscriber "
                        "indisponível."
                    ),
                )

            elif (
                not subscriber.accepts(
                    event
                )
            ):

                result.finish(
                    success=True,
                    ignored=True,
                    message=(
                        "Evento "
                        "ignorado."
                    ),
                )

            else:

                context.register_attempt()

                subscriber.handle(
                    event
                )

                result.finish(
                    success=True,
                )

        except Exception as exc:

            context.register_error(
                str(exc)
            )

            result.finish(
                success=False,
                exception=str(
                    exc
                ),
            )

        self.results.append(
            result
        )

        return result

    def clear(
        self,
    ) -> None:
        """
        Remove todos
        os resultados.
        """

        self.results.clear()

