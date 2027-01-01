"""
Audio Copilot

Sincronizador de
estado do
Console.
"""

from __future__ import annotations

from console_snapshot.console_snapshot import (
    ConsoleSnapshot,
)

from state_synchronizer.change_set import (
    ChangeSet,
)
from state_synchronizer.graph_synchronizer import (
    GraphSynchronizer,
)
from state_synchronizer.model_synchronizer import (
    ModelSynchronizer,
)
from state_synchronizer.snapshot_comparer import (
    SnapshotComparer,
)
from state_synchronizer.synchronization_state import (
    SynchronizationState,
)


class StateSynchronizer:
    """
    Coordena todo o
    processo de
    sincronização
    entre snapshots,
    Console Model e
    Audio Signal
    Graph.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa o
        sincronizador.
        """

        self._state = (
            SynchronizationState.IDLE
        )

        self._comparer = (
            SnapshotComparer()
        )

        self._model = (
            ModelSynchronizer()
        )

        self._graph = (
            GraphSynchronizer()
        )

        self._last_changes = (
            ChangeSet()
        )

    @property
    def state(
        self,
    ) -> SynchronizationState:
        """
        Retorna o
        estado atual.
        """

        return (
            self._state
        )

    @property
    def comparer(
        self,
    ) -> SnapshotComparer:
        """
        Retorna o
        comparador.
        """

        return (
            self._comparer
        )

    @property
    def model(
        self,
    ) -> ModelSynchronizer:
        """
        Retorna o
        sincronizador
        do modelo.
        """

        return (
            self._model
        )

    @property
    def graph(
        self,
    ) -> GraphSynchronizer:
        """
        Retorna o
        sincronizador
        do grafo.
        """

        return (
            self._graph
        )

    @property
    def last_changes(
        self,
    ) -> ChangeSet:
        """
        Retorna o
        último conjunto
        de alterações.
        """

        return (
            self._last_changes
        )

    def synchronize(
        self,
        previous: ConsoleSnapshot,
        current: ConsoleSnapshot,
    ) -> ChangeSet:
        """
        Sincroniza o
        estado interno.
        """

        self._state = (
            SynchronizationState.COMPARING
        )

        changes = (
            self._comparer.compare(
                previous,
                current,
            )
        )

        self._last_changes = (
            changes
        )

        self._state = (
            SynchronizationState.SYNCHRONIZING
        )

        self._model.synchronize(
            changes,
        )

        self._graph.synchronize(
            changes,
        )

        self._state = (
            SynchronizationState.FINISHED
        )

        return (
            changes
        )

    def reset(
        self,
    ) -> None:
        """
        Reinicia o
        sincronizador.
        """

        self._state = (
            SynchronizationState.IDLE
        )

        self._last_changes.clear()

        self._model.clear()

        self._graph.clear()

    def has_changes(
        self,
    ) -> bool:
        """
        Indica se há
        alterações
        registradas.
        """

        return (
            self._last_changes
            .has_changes
        )

