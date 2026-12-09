"""
Audio Copilot IPP

Categorias de
processadores.
"""

from enum import (
    Enum,
)


class ProcessorCategory(
    Enum,
):
    """
    Categorias gerais dos
    processadores de áudio.
    """

    DYNAMICS = (
        "Dynamics"
    )

    EQUALIZATION = (
        "Equalization"
    )

    EFFECTS = (
        "Effects"
    )

    ROUTING = (
        "Routing"
    )

    def __str__(
        self,
    ) -> str:
        """
        Retorna a descrição
        da categoria.
        """

        return (
            self.value
        )
