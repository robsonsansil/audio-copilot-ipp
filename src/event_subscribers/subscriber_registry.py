"""
Registro de
assinantes do
Event Bus.

I-100.9
"""

from dataclasses import (
    dataclass,
    field,
)

from event_bus.event_subscriber import (
    EventSubscriber,
)


@dataclass(slots=True)
class SubscriberRegistry:
    """
    Mantém o
    cadastro dos
    assinantes.
    """

    subscribers: list[
        EventSubscriber
    ] = field(
        default_factory=list,
    )

    @property
    def total_subscribers(
        self,
    ) -> int:
        """
        Total de
        assinantes.
        """

        return len(
            self.subscribers
        )

    @property
    def is_empty(
        self,
    ) -> bool:
        """
        Indica se não
        existem
        assinantes.
        """

        return (
            self.total_subscribers
            == 0
        )

    @property
    def first(
        self,
    ) -> EventSubscriber | None:
        """
        Primeiro
        assinante.
        """

        if (
            self.is_empty
        ):
            return None

        return (
            self.subscribers[0]
        )

    @property
    def last(
        self,
    ) -> EventSubscriber | None:
        """
        Último
        assinante.
        """

        if (
            self.is_empty
        ):
            return None

        return (
            self.subscribers[-1]
        )

    def add(
        self,
        subscriber: EventSubscriber,
    ) -> bool:
        """
        Adiciona um
        assinante.

        Retorna False
        caso já esteja
        registrado.
        """

        if (
            subscriber
            in self.subscribers
        ):
            return False

        self.subscribers.append(
            subscriber
        )

        return True

    def remove(
        self,
        subscriber: EventSubscriber,
    ) -> bool:
        """
        Remove um
        assinante.
        """

        if (
            subscriber
            not in self.subscribers
        ):
            return False

        self.subscribers.remove(
            subscriber
        )

        return True

    def contains(
        self,
        subscriber: EventSubscriber,
    ) -> bool:
        """
        Verifica se o
        assinante está
        registrado.
        """

        return (
            subscriber
            in self.subscribers
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todos
        os assinantes.
        """

        self.subscribers.clear()

    def to_list(
        self,
    ) -> list[
        EventSubscriber
    ]:
        """
        Retorna uma
        cópia da lista.
        """

        return list(
            self.subscribers
        )

    def __len__(
        self,
    ) -> int:
        """
        Quantidade de
        assinantes.
        """

        return (
            self.total_subscribers
        )

    def __iter__(
        self,
    ):
        """
        Iterador dos
        assinantes.
        """

        return iter(
            self.subscribers
        )

