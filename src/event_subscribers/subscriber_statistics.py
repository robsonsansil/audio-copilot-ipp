"""
Estatísticas dos
assinantes do
Event Bus.

I-100.9
"""

from dataclasses import (
    dataclass,
)


@dataclass(slots=True)
class SubscriberStatistics:
    """
    Estatísticas de
    entrega dos
    assinantes.
    """

    total_subscribers: int = 0

    active_subscribers: int = 0

    disabled_subscribers: int = 0

    failed_subscribers: int = 0

    paused_subscribers: int = 0

    total_events: int = 0

    successful_deliveries: int = 0

    failed_deliveries: int = 0

    ignored_events: int = 0

    @property
    def success_rate(
        self,
    ) -> float:
        """
        Taxa de
        sucesso.
        """

        if (
            self.total_events
            == 0
        ):
            return 0.0

        return (
            self.successful_deliveries
            / self.total_events
        ) * 100

    @property
    def failure_rate(
        self,
    ) -> float:
        """
        Taxa de
        falhas.
        """

        if (
            self.total_events
            == 0
        ):
            return 0.0

        return (
            self.failed_deliveries
            / self.total_events
        ) * 100

    @property
    def ignored_rate(
        self,
    ) -> float:
        """
        Taxa de
        eventos
        ignorados.
        """

        if (
            self.total_events
            == 0
        ):
            return 0.0

        return (
            self.ignored_events
            / self.total_events
        ) * 100

    @property
    def active_rate(
        self,
    ) -> float:
        """
        Percentual de
        assinantes
        ativos.
        """

        if (
            self.total_subscribers
            == 0
        ):
            return 0.0

        return (
            self.active_subscribers
            / self.total_subscribers
        ) * 100

    @property
    def availability_rate(
        self,
    ) -> float:
        """
        Percentual de
        assinantes
        disponíveis.
        """

        if (
            self.total_subscribers
            == 0
        ):
            return 0.0

        available = (
            self.active_subscribers
            + self.paused_subscribers
        )

        return (
            available
            / self.total_subscribers
        ) * 100

    def register_success(
        self,
    ) -> None:
        """
        Registra uma
        entrega com
        sucesso.
        """

        self.total_events += 1
        self.successful_deliveries += 1

    def register_failure(
        self,
    ) -> None:
        """
        Registra uma
        falha.
        """

        self.total_events += 1
        self.failed_deliveries += 1

    def register_ignored(
        self,
    ) -> None:
        """
        Registra um
        evento
        ignorado.
        """

        self.total_events += 1
        self.ignored_events += 1

    def reset(
        self,
    ) -> None:
        """
        Reinicia todas
        as estatísticas.
        """

        self.total_subscribers = 0

        self.active_subscribers = 0

        self.disabled_subscribers = 0

        self.failed_subscribers = 0

        self.paused_subscribers = 0

        self.total_events = 0

        self.successful_deliveries = 0

        self.failed_deliveries = 0

        self.ignored_events = 0

