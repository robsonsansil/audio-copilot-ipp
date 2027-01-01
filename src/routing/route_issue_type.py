"""
Audio Copilot 

Tipos de
problemas
de rotas.
"""

from enum import (
    Enum,
)


class RouteIssueType(
    Enum,
):
    """
    Define os tipos de
    problemas que podem
    ser encontrados
    durante a análise
    do grafo de
    roteamento.

    Cada tipo identifica
    uma categoria de
    inconsistência no
    fluxo de áudio.
    """

    NO_DESTINATION = (
        "no_destination"
    )

    ORPHAN_BUS = (
        "orphan_bus"
    )

    UNUSED_FX = (
        "unused_fx"
    )

    LOOP = (
        "loop"
    )

    FLOW_BREAK = (
        "flow_break"
    )

    INCONSISTENCY = (
        "inconsistency"
    )

