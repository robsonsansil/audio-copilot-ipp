"""
Contexto de
execução de um
assinante.

I-100.9
"""

from dataclasses import (
    dataclass,
    field,
)
from datetime import (
    datetime,
)

from event_bus.event import (
    Event,
)
from event_subscribers.subscriber_status import (
    SubscriberStatus,
)


@dataclass(slots=True)
class SubscriberContext:
    """
    Contexto de
    processamento
    de um
    assinante.
    """

    subscriber: str

    event: Event

    status: SubscriberStatus = (
        SubscriberStatus.ACTIVE
    )

    attempts: int = 0

    max_attempts: int = 3

    created_at: datetime = field(
        default_factory=datetime.now,
    )

    last_execution: datetime | None = (
        None
    )

    last_error: str = ""

    @property
    def has_error(
        self,
    ) -> bool:
        """
        Possui erro.
        """

        return (
            self.last_error
            != ""
        )

    @property
    def can_execute(
        self,
    ) -> bool:
        """
        Pode executar.
        """

        return (
            self.status.can_receive
            and self.attempts
            < self.max_attempts
        )

    @property
    def remaining_attempts(
        self,
    ) -> int:
        """
        Tentativas
        restantes.
        """

        remaining = (
            self.max_attempts
            - self.attempts
        )

        return max(
            remaining,
            0,
        )

    @property
    def exhausted(
        self,
    ) -> bool:
        """
        Todas as
        tentativas
        foram
        utilizadas.
        """

        return (
            self.attempts
            >= self.max_attempts
        )

    def register_attempt(
        self,
    ) -> None:
        """
        Registra uma
        tentativa.
        """

        self.attempts += (
            1
        )

        self.last_execution = (
            datetime.now()
        )

    def register_error(
        self,
        message: str,
    ) -> None:
        """
        Registra um
        erro.
        """

        self.last_error = (
            message
        )

        self.status = (
            SubscriberStatus.FAILED
        )

        self.last_execution = (
            datetime.now()
        )

    def clear_error(
        self,
    ) -> None:
        """
        Limpa o erro.
        """

        self.last_error = ""

        if (
            self.status.is_failed
        ):
            self.status = (
                SubscriberStatus.ACTIVE
            )

    def reset(
        self,
    ) -> None:
        """
        Reinicia o
        contexto.
        """

        self.attempts = 0

        self.last_execution = (
            None
        )

        self.last_error = ""

        self.status = (
            SubscriberStatus.ACTIVE
        )

