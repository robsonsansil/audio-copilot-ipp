"""
Snapshot do
Continuous
Monitoring.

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
class MonitoringSnapshot:
    """
    Representa um
    snapshot do
    estado atual do
    sistema.
    """

    id: str = ""

    timestamp: datetime = field(
        default_factory=datetime.now,
    )

    console_state: object | None = (
        None
    )

    signal_graph: object | None = (
        None
    )

    metadata: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    @property
    def has_console_state(
        self,
    ) -> bool:
        """
        Possui estado
        do Console
        Model.
        """

        return (
            self.console_state
            is not None
        )

    @property
    def has_signal_graph(
        self,
    ) -> bool:
        """
        Possui estado
        do Audio
        Signal Graph.
        """

        return (
            self.signal_graph
            is not None
        )

    @property
    def has_metadata(
        self,
    ) -> bool:
        """
        Possui
        metadados.
        """

        return bool(
            self.metadata
        )

    @property
    def is_empty(
        self,
    ) -> bool:
        """
        Snapshot sem
        informações.
        """

        return (
            not self.has_console_state
            and not self.has_signal_graph
            and not self.has_metadata
        )

    def clear(
        self,
    ) -> None:
        """
        Limpa o
        snapshot.
        """

        self.id = ""

        self.timestamp = (
            datetime.now()
        )

        self.console_state = (
            None
        )

        self.signal_graph = (
            None
        )

        self.metadata.clear()

    def clone(
        self,
    ) -> "MonitoringSnapshot":
        """
        Retorna uma
        cópia do
        snapshot.
        """

        return MonitoringSnapshot(
            id=self.id,
            timestamp=self.timestamp,
            console_state=(
                self.console_state
            ),
            signal_graph=(
                self.signal_graph
            ),
            metadata=dict(
                self.metadata
            ),
        )

