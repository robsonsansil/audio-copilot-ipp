"""
Audio Copilot

Conjunto de
alterações entre
dois snapshots.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)

from state_synchronizer.change_record import (
    ChangeRecord,
)


@dataclass(
    slots=True,
)
class ChangeSet:
    """
    Representa todas
    as alterações
    encontradas entre
    dois snapshots.
    """

    changes: list[
        ChangeRecord
    ] = field(
        default_factory=list,
    )

    def add(
        self,
        change: ChangeRecord,
    ) -> None:
        """
        Adiciona uma
        alteração ao
        conjunto.
        """

        self.changes.append(
            change,
        )

    def extend(
        self,
        changes: list[
            ChangeRecord
        ],
    ) -> None:
        """
        Adiciona várias
        alterações ao
        conjunto.
        """

        self.changes.extend(
            changes,
        )

    @property
    def total_changes(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        alterações.
        """

        return len(
            self.changes,
        )

    @property
    def has_changes(
        self,
    ) -> bool:
        """
        Indica se há
        alterações.
        """

        return (
            self.total_changes
            > 0
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todas
        as alterações.
        """

        self.changes.clear()

    def __len__(
        self,
    ) -> int:
        """
        Retorna o
        número de
        alterações.
        """

        return (
            self.total_changes
        )

    def __iter__(
        self,
    ):
        """
        Permite iterar
        sobre as
        alterações.
        """

        return iter(
            self.changes,
        )

    def __bool__(
        self,
    ) -> bool:
        """
        Permite avaliar
        se existem
        alterações.
        """

        return (
            self.has_changes
        )

