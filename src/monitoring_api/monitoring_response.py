"""
Resposta da
Monitoring API.

I-100.10
"""

from dataclasses import (
    dataclass,
    field,
)
from datetime import (
    datetime,
)


@dataclass(slots=True)
class MonitoringResponse:
    """
    Representa a
    resposta de uma
    consulta da
    Monitoring API.
    """

    success: bool = True

    timestamp: datetime = field(
        default_factory=datetime.now,
    )

    status: object | None = None

    snapshot: object | None = None

    history: list[
        object
    ] = field(
        default_factory=list,
    )

    metrics: object | None = None

    events: list[
        object
    ] = field(
        default_factory=list,
    )

    statistics: object | None = None

    console_model: object | None = None

    signal_graph: object | None = None

    message: str = ""

    @property
    def has_status(
        self,
    ) -> bool:
        """
        Possui estado
        operacional.
        """

        return (
            self.status
            is not None
        )

    @property
    def has_snapshot(
        self,
    ) -> bool:
        """
        Possui último
        snapshot.
        """

        return (
            self.snapshot
            is not None
        )

    @property
    def has_history(
        self,
    ) -> bool:
        """
        Possui
        histórico.
        """

        return (
            len(
                self.history
            )
            > 0
        )

    @property
    def has_metrics(
        self,
    ) -> bool:
        """
        Possui
        métricas.
        """

        return (
            self.metrics
            is not None
        )

    @property
    def has_events(
        self,
    ) -> bool:
        """
        Possui
        eventos.
        """

        return (
            len(
                self.events
            )
            > 0
        )

    @property
    def has_statistics(
        self,
    ) -> bool:
        """
        Possui
        estatísticas.
        """

        return (
            self.statistics
            is not None
        )

    @property
    def has_console_model(
        self,
    ) -> bool:
        """
        Possui o
        Console Model.
        """

        return (
            self.console_model
            is not None
        )

    @property
    def has_signal_graph(
        self,
    ) -> bool:
        """
        Possui o
        Signal Graph.
        """

        return (
            self.signal_graph
            is not None
        )

    @property
    def is_empty(
        self,
    ) -> bool:
        """
        Não possui
        dados.
        """

        return (
            not self.has_status
            and not self.has_snapshot
            and not self.has_history
            and not self.has_metrics
            and not self.has_events
            and not self.has_statistics
            and not self.has_console_model
            and not self.has_signal_graph
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todo o
        conteúdo da
        resposta.
        """

        self.status = None
        self.snapshot = None

        self.history.clear()

        self.metrics = None

        self.events.clear()

        self.statistics = None

        self.console_model = None

        self.signal_graph = None

        self.message = ""

    def clone(
        self,
    ) -> "MonitoringResponse":
        """
        Retorna uma
        cópia da
        resposta.
        """

        return MonitoringResponse(
            success=self.success,
            status=self.status,
            snapshot=self.snapshot,
            history=list(
                self.history
            ),
            metrics=self.metrics,
            events=list(
                self.events
            ),
            statistics=self.statistics,
            console_model=(
                self.console_model
            ),
            signal_graph=(
                self.signal_graph
            ),
            message=self.message,
        )

