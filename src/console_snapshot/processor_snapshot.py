"""
Audio Copilot

Snapshot de um
processador do
console.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)


@dataclass(
    slots=True,
)
class ProcessorSnapshot:
    """
    Representa o
    estado completo
    de um processador
    de áudio.
    """

    processor_id: int = (
        0
    )

    name: str = (
        ""
    )

    processor_type: str = (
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

    parameters: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    inputs: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    outputs: dict[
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

        self.processor_type = (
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

        self.parameters.clear()

        self.inputs.clear()

        self.outputs.clear()

        self.metadata.clear()

