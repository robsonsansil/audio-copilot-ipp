"""
Assinante base do
Event Bus.

I-100.8
"""

from __future__ import annotations

from abc import (
    ABC,
    abstractmethod,
)

from event_bus.event import (
    Event,
)


class EventSubscriber(
    ABC,
):
    """
    Classe base para
    todos os
    assinantes do
    Event Bus.
    """

    def __init__(
        self,
        name: str,
    ) -> None:
        """
        Inicializa o
        assinante.
        """

        self.name = (
            name
        )

        self.enabled = (
            True
        )

    @property
    def is_enabled(
        self,
    ) -> bool:
        """
        Indica se o
        assinante está
        habilitado.
        """

        return (
            self.enabled
        )

    def enable(
        self,
    ) -> None:
        """
        Habilita o
        assinante.
        """

        self.enabled = (
            True
        )

    def disable(
        self,
    ) -> None:
        """
        Desabilita o
        assinante.
        """

        self.enabled = (
            False
        )

    @abstractmethod
    def accepts(
        self,
        event: Event,
    ) -> bool:
        """
        Verifica se o
        evento deve ser
        processado.
        """

    @abstractmethod
    def handle(
        self,
        event: Event,
    ) -> None:
        """
        Processa um
        evento.
        """

    def notify(
        self,
        event: Event,
    ) -> bool:
        """
        Notifica o
        assinante.

        Retorna True
        caso o evento
        tenha sido
        processado.
        """

        if (
            not self.enabled
        ):
            return (
                False
            )

        if (
            not self.accepts(
                event,
            )
        ):
            return (
                False
            )

        self.handle(
            event,
        )

        return (
            True
        )

    def __repr__(
        self,
    ) -> str:
        """
        Representação
        textual.
        """

        return (
            f"{self.__class__.__name__}"
            f"("
            f"name='{self.name}', "
            f"enabled={self.enabled}"
            f")"
        )

