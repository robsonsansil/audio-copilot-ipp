"""
Audio Copilot

Detector principal
de alterações.
"""

from __future__ import annotations

from change_detector.bus_change_detector import (
    BusChangeDetector,
)
from change_detector.channel_change_detector import (
    ChannelChangeDetector,
)
from change_detector.processing_change_detector import (
    ProcessingChangeDetector,
)
from change_detector.routing_change_detector import (
    RoutingChangeDetector,
)

from console_snapshot.console_snapshot import (
    ConsoleSnapshot,
)

from state_synchronizer.change_set import (
    ChangeSet,
)


class ChangeDetector:
    """
    Coordena todos os
    detectores de
    alterações.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa os
        detectores.
        """

        self._channel = (
            ChannelChangeDetector()
        )

        self._bus = (
            BusChangeDetector()
        )

        self._processing = (
            ProcessingChangeDetector()
        )

        self._routing = (
            RoutingChangeDetector()
        )

    @property
    def channel_detector(
        self,
    ) -> ChannelChangeDetector:
        """
        Retorna o
        detector de
        canais.
        """

        return (
            self._channel
        )

    @property
    def bus_detector(
        self,
    ) -> BusChangeDetector:
        """
        Retorna o
        detector de
        barramentos.
        """

        return (
            self._bus
        )

    @property
    def processing_detector(
        self,
    ) -> ProcessingChangeDetector:
        """
        Retorna o
        detector de
        processamento.
        """

        return (
            self._processing
        )

    @property
    def routing_detector(
        self,
    ) -> RoutingChangeDetector:
        """
        Retorna o
        detector de
        roteamento.
        """

        return (
            self._routing
        )

    def detect(
        self,
        previous: ConsoleSnapshot,
        current: ConsoleSnapshot,
    ) -> ChangeSet:
        """
        Detecta todas as
        alterações entre
        dois snapshots.
        """

        changes = (
            ChangeSet()
        )

        self._merge(
            changes,
            self._channel.detect(
                previous.channels,
                current.channels,
            ),
        )

        self._merge(
            changes,
            self._bus.detect(
                previous.buses,
                current.buses,
            ),
        )

        self._merge(
            changes,
            self._processing.detect(
                previous.processors,
                current.processors,
            ),
        )

        self._merge(
            changes,
            self._routing.detect(
                previous.routing,
                current.routing,
            ),
        )

        return (
            changes
        )

    def has_changes(
        self,
        previous: ConsoleSnapshot,
        current: ConsoleSnapshot,
    ) -> bool:
        """
        Indica se houve
        alterações.
        """

        return (
            self.detect(
                previous,
                current,
            ).has_changes
        )

    def _merge(
        self,
        target: ChangeSet,
        source: ChangeSet,
    ) -> None:
        """
        Une dois
        conjuntos de
        alterações.
        """

        for change in (
            source.changes
        ):
            target.add(
                change,
            )

