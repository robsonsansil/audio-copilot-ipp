"""
Audio Copilot IPP

Detector de
destinos de
monitoramento.
"""

from monitoring.monitor_destination_mapper import (
    MonitorDestinationMapper,
)

from monitoring.monitor_destination_repository import (
    MonitorDestinationRepository,
)


class MonitorDestinationDetector:
    """
    Detecta os destinos de
    monitoramento presentes
    em um Snapshot do console.
    """

    def __init__(
        self,
    ) -> None:

        self._mapper = (
            MonitorDestinationMapper()
        )

    def detect(
        self,
        snapshot: dict | None,
    ) -> MonitorDestinationRepository:
        """
        Detecta os destinos de
        monitoramento existentes
        no Snapshot.
        """

        if (
            snapshot is None
        ):

            return (
                MonitorDestinationRepository()
            )

        return (
            self._mapper.map(
                snapshot,
            )
        )
