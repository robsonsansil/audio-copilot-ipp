"""
Resultado da
entrega de um
evento.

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


@dataclass(slots=True)
class SubscriberResult:
    """
    Resultado da
    entrega de um
    evento para um
    assinante.
    """

    subscriber: str

    event: Event

    success: bool = True

    ignored: bool = False

    message: str = ""

    exception: str = ""

    started_at: datetime = field(
        default_factory=datetime.now,
    )

    finished_at: datetime | None = (
        None
    )

    @property
    def has_message(
        self,
    ) -> bool:
        """
        Possui
        mensagem.
        """

        return (
            self.message
            != ""
        )

    @property
    def has_exception(
        self,
    ) -> bool:
        """
        Possui
        exceção.
        """

        return (
            self.exception
            != ""
        )

    @property
    def completed(
        self,
    ) -> bool:
        """
        Indica se a
        entrega foi
        concluída.
        """

        return (
            self.finished_at
            is not None
        )

    @property
    def failed(
        self,
    ) -> bool:
        """
        Indica falha
        na entrega.
        """

        return (
            not self.success
            and not self.ignored
        )

    @property
    def duration(
        self,
    ) -> float | None:
        """
        Tempo de
        execução em
        segundos.
        """

        if (
            self.finished_at
            is None
        ):
            return None

        return (
            self.finished_at
            - self.started_at
        ).total_seconds()

    def finish(
        self,
        success: bool = True,
        ignored: bool = False,
        message: str = "",
        exception: str = "",
    ) -> None:
        """
        Finaliza a
        entrega.
        """

        self.success = (
            success
        )

        self.ignored = (
            ignored
        )

        self.message = (
            message
        )

        self.exception = (
            exception
        )

        self.finished_at = (
            datetime.now()
        )

