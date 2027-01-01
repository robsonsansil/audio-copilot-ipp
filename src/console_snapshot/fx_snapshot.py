"""
Audio Copilot

Snapshot de um
processador de
efeitos (FX).
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)


@dataclass(
    slots=True,
)
class FxSnapshot:
    """
    Representa o
    estado completo
    de um processador
    de efeitos.
    """

    fx_id: int = (
        0
    )

    name: str = (
        ""
    )

    processor: str = (
        ""
    )

    preset: str = (
        ""
    )

    enabled: bool = (
        True
    )

    bypass: bool = (
        False
    )

    input_level: float = (
        0.0
    )

    output_level: float = (
        0.0
    )

    mix: float = (
        100.0
    )

    parameters: dict[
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
        Restaura o
        processador
        para os valores
        padrão.
        """

        self.name = (
            ""
        )

        self.processor = (
            ""
        )

        self.preset = (
            ""
        )

        self.enabled = (
            True
        )

        self.bypass = (
            False
        )

        self.input_level = (
            0.0
        )

        self.output_level = (
            0.0
        )

        self.mix = (
            100.0
        )

        self.parameters.clear()

        self.routing.clear()

        self.metadata.clear()

