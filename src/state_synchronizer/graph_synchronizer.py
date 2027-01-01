"""
Audio Copilot

Sincronizador do
Audio Signal
Graph.
"""

from __future__ import annotations

from state_synchronizer.change_set import (
    ChangeSet,
)


class GraphSynchronizer:
    """
    Responsável por
    sincronizar o
    Audio Signal
    Graph utilizando
    um ChangeSet.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa o
        sincronizador.
        """

        self._graph: object | None = (
            None
        )

        self._last_changes = (
            ChangeSet()
        )

    @property
    def graph(
        self,
    ) -> object | None:
        """
        Retorna o
        grafo
        sincronizado.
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
        de alterações
        aplicado.
        """

        return (
            self._last_changes
        )

    def attach_graph(
        self,
        graph: object,
    ) -> None:
        """
        Associa um
        Audio Signal
        Graph ao
        sincronizador.
        """

        self._graph = (
            graph
        )

    def synchronize(
        self,
        changes: ChangeSet,
    ) -> None:
        """
        Sincroniza o
        grafo.

        Nesta primeira
        implementação,
        apenas registra
        o conjunto de
        alterações.
        """

        self._last_changes = (
            changes
        )

    def clear(
        self,
    ) -> None:
        """
        Limpa o estado
        interno.
        """

        self._last_changes = (
            ChangeSet()
        )

    def has_graph(
        self,
    ) -> bool:
        """
        Indica se existe
        um grafo
        associado.
        """

        return (
            self._graph
            is not None
        )

