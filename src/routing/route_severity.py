"""
Audio Copilot 

Severidade de
diagnóstico
de rotas.
"""

from enum import (
    Enum,
)


class RouteSeverity(
    Enum,
):
    """
    Define o nível de
    severidade de um
    problema encontrado
    durante a análise
    das rotas.

    Os níveis permitem
    priorizar quais
    problemas devem ser
    corrigidos primeiro.
    """

    INFO = (
        "info"
    )

    WARNING = (
        "warning"
    )

    ERROR = (
        "error"
    )

    CRITICAL = (
        "critical"
    )

