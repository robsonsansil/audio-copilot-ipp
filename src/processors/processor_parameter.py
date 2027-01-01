"""
Audio Copilot 

Parâmetro de
processador.
"""

from dataclasses import (
    dataclass,
)


@dataclass
class ProcessorParameter:
    """
    Representa um
    parâmetro de um
    processador de
    áudio.

    Um parâmetro define
    uma configuração
    específica de um
    processador,
    permitindo abstrair
    diferenças entre
    fabricantes.

    Exemplos de
    parâmetros:

    - Threshold
    - Ratio
    - Attack
    - Release
    - Gain
    - Frequency
    - Q
    - Mix
    - Enabled
    - Bypass
    """

    name: str

    value: (
        int
        | float
        | bool
        | str
        | None
    ) = None

    unit: (
        str
        | None
    ) = None

    minimum: (
        float
        | None
    ) = None

    maximum: (
        float
        | None
    ) = None

    default: (
        int
        | float
        | bool
        | str
        | None
    ) = None

    description: (
        str
        | None
    ) = None

    def has_limits(
        self,
    ) -> bool:
        """
        Informa se o
        parâmetro possui
        limites mínimo e
        máximo.
        """

        return (
            self.minimum
            is not None
            and
            self.maximum
            is not None
        )

    def has_unit(
        self,
    ) -> bool:
        """
        Informa se o
        parâmetro possui
        unidade de
        medida.
        """

        return (
            self.unit
            is not None
        )

