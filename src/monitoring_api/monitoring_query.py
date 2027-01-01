"""
Consulta da
Monitoring API.

I-100.10
"""

from dataclasses import (
    dataclass,
    field,
)


@dataclass(slots=True)
class MonitoringQuery:
    """
    Representa uma
    consulta para a
    Monitoring API.
    """

    include_status: bool = True

    include_snapshot: bool = False

    include_history: bool = False

    include_metrics: bool = False

    include_events: bool = False

    include_statistics: bool = False

    include_console_model: bool = False

    include_signal_graph: bool = False

    limit: int = 100

    filters: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    @property
    def is_empty(
        self,
    ) -> bool:
        """
        Nenhuma área
        foi solicitada.
        """

        return not any(
            (
                self.include_status,
                self.include_snapshot,
                self.include_history,
                self.include_metrics,
                self.include_events,
                self.include_statistics,
                self.include_console_model,
                self.include_signal_graph,
            )
        )

    @property
    def has_filters(
        self,
    ) -> bool:
        """
        Possui filtros.
        """

        return (
            len(
                self.filters
            )
            > 0
        )

    def add_filter(
        self,
        name: str,
        value: object,
    ) -> None:
        """
        Adiciona um
        filtro.
        """

        self.filters[
            name
        ] = value

    def remove_filter(
        self,
        name: str,
    ) -> None:
        """
        Remove um
        filtro.
        """

        self.filters.pop(
            name,
            None,
        )

    def clear_filters(
        self,
    ) -> None:
        """
        Remove todos
        os filtros.
        """

        self.filters.clear()

    def contains_filter(
        self,
        name: str,
    ) -> bool:
        """
        Verifica se um
        filtro existe.
        """

        return (
            name
            in self.filters
        )

    def get_filter(
        self,
        name: str,
        default: object = None,
    ) -> object:
        """
        Obtém um
        filtro.
        """

        return self.filters.get(
            name,
            default,
        )

    def clone(
        self,
    ) -> "MonitoringQuery":
        """
        Retorna uma
        cópia da
        consulta.
        """

        return MonitoringQuery(
            include_status=(
                self.include_status
            ),
            include_snapshot=(
                self.include_snapshot
            ),
            include_history=(
                self.include_history
            ),
            include_metrics=(
                self.include_metrics
            ),
            include_events=(
                self.include_events
            ),
            include_statistics=(
                self.include_statistics
            ),
            include_console_model=(
                self.include_console_model
            ),
            include_signal_graph=(
                self.include_signal_graph
            ),
            limit=self.limit,
            filters=dict(
                self.filters
            ),
        )

