"""
Audio Copilot

Registro de uma
alteração entre
dois snapshots.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)
from datetime import (
    datetime,
)

from state_synchronizer.change_type import (
    ChangeType,
)


@dataclass(
    slots=True,
)
class ChangeRecord:
    """
    Representa uma
    única alteração
    encontrada entre
    dois snapshots.
    """

    object_type: str = (
        ""
    )

    object_name: str = (
        ""
    )

    property_name: str = (
        ""
    )

    change_type: ChangeType = (
        ChangeType.UPDATED
    )

    old_value: object | None = (
        None
    )

    new_value: object | None = (
        None
    )

    timestamp: datetime = field(
        default_factory=datetime.now,
    )

    def is_created(
        self,
    ) -> bool:
        """
        Indica se o
        objeto foi
        criado.
        """

        return (
            self.change_type
            == ChangeType.CREATED
        )

    def is_updated(
        self,
    ) -> bool:
        """
        Indica se o
        objeto foi
        atualizado.
        """

        return (
            self.change_type
            == ChangeType.UPDATED
        )

    def is_removed(
        self,
    ) -> bool:
        """
        Indica se o
        objeto foi
        removido.
        """

        return (
            self.change_type
            == ChangeType.REMOVED
        )

    def is_moved(
        self,
    ) -> bool:
        """
        Indica se o
        objeto foi
        movido.
        """

        return (
            self.change_type
            == ChangeType.MOVED
        )

    def is_unchanged(
        self,
    ) -> bool:
        """
        Indica se não
        houve alteração.
        """

        return (
            self.change_type
            == ChangeType.UNCHANGED
        )

