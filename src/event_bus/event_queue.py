"""
Fila interna do
Event Bus.

I-100.8
"""

from collections import (
    deque,
)

from event_bus.event import (
    Event,
)


class EventQueue:
    """
    Fila FIFO de
    eventos.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa a
        fila.
        """

        self._queue: deque[
            Event
        ] = deque()

    @property
    def size(
        self,
    ) -> int:
        """
        Quantidade de
        eventos.
        """

        return len(
            self._queue
        )

    @property
    def is_empty(
        self,
    ) -> bool:
        """
        Indica se a
        fila está
        vazia.
        """

        return (
            self.size
            == 0
        )

    def push(
        self,
        event: Event,
    ) -> None:
        """
        Adiciona um
        evento.
        """

        self._queue.append(
            event
        )

    def pop(
        self,
    ) -> Event | None:
        """
        Remove o
        primeiro
        evento.
        """

        if (
            self.is_empty
        ):
            return None

        return (
            self._queue.popleft()
        )

    def peek(
        self,
    ) -> Event | None:
        """
        Retorna o
        primeiro
        evento.
        """

        if (
            self.is_empty
        ):
            return None

        return (
            self._queue[0]
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todos
        os eventos.
        """

        self._queue.clear()

    def extend(
        self,
        events: list[
            Event
        ],
    ) -> None:
        """
        Adiciona
        vários
        eventos.
        """

        self._queue.extend(
            events
        )

    def to_list(
        self,
    ) -> list[
        Event
    ]:
        """
        Retorna uma
        lista dos
        eventos.
        """

        return list(
            self._queue
        )

    def __len__(
        self,
    ) -> int:
        """
        Quantidade de
        eventos.
        """

        return (
            self.size
        )

    def __iter__(
        self,
    ):
        """
        Iterador da
        fila.
        """

        return iter(
            self._queue
        )

