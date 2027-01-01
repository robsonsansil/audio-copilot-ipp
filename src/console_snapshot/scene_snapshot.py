"""
Audio Copilot

Snapshot de uma
cena do console.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)

from datetime import (
    datetime,
)


@dataclass(
    slots=True,
)
class SceneSnapshot:
    """
    Representa uma
    cena armazenada
    no console.
    """

    scene_id: int = (
        0
    )

    name: str = (
        ""
    )

    description: str = (
        ""
    )

    author: str = (
        ""
    )

    created_at: (
        datetime | None
    ) = (
        None
    )

    modified_at: (
        datetime | None
    ) = (
        None
    )

    active: bool = (
        False
    )

    locked: bool = (
        False
    )

    parameters: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    channels: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    buses: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    fx: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    routing: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    metadata: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    def reset(
        self,
    ) -> None:
        """
        Restaura a
        cena para os
        valores padrão.
        """

        self.name = (
            ""
        )

        self.description = (
            ""
        )

        self.author = (
            ""
        )

        self.created_at = (
            None
        )

        self.modified_at = (
            None
        )

        self.active = (
            False
        )

        self.locked = (
            False
        )

        self.parameters.clear()

        self.channels.clear()

        self.buses.clear()

        self.fx.clear()

        self.routing.clear()

        self.metadata.clear()

