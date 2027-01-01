"""
Audio Copilot

Sincronizador do
Console Model.
"""

from __future__ import annotations

from state_synchronizer.change_set import (
    ChangeSet,
)


class ModelSynchronizer:
    """
    Responsável por
    sincronizar o
    Console Model
    utilizando um
    ChangeSet.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa o
        sincronizador.
        """

        self._model: object | None = (
            None
        )

        self._last_changes = (
            ChangeSet()
        )

    @property
    def model(
        self,
    ) -> object | None:
        """
        Retorna o
        modelo
        sincronizado.
        """

        return (
            self._model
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

    def attach_model(
        self,
        model: object,
    ) -> None:
        """
        Associa um
        Console Model
        ao
        sincronizador.
        """

        self._model = (
            model
        )

    def synchronize(
        self,
        changes: ChangeSet,
    ) -> None:
        """
        Sincroniza o
        modelo.

        Nesta fase da
        arquitetura,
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

    def has_model(
        self,
    ) -> bool:
        """
        Indica se existe
        um modelo
        associado.
        """

        return (
            self._model
            is not None
        )

