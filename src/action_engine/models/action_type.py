"""
Audio Copilot
Action Engine - ActionType

M2.1 — Models

Define os tipos oficiais de ações suportadas pelo Action Engine.

Este módulo contém exclusivamente a enumeração oficial dos tipos de
ações. Nenhuma lógica de negócio deve ser implementada aqui.
"""

from __future__ import annotations

from enum import Enum


class ActionType(str, Enum):
    """
    Tipos oficiais de ações do Action Engine.

    Cada valor representa uma categoria de ação que poderá ser
    executada por um Executor especializado.

    Novos tipos somente poderão ser adicionados mediante atualização
    do M2.1_SPEC.md.
    """

    GAIN = "GAIN"
    EQ = "EQ"
    COMPRESSOR = "COMPRESSOR"
    GATE = "GATE"
    HPF = "HPF"
    LPF = "LPF"
    AUX = "AUX"
    FX = "FX"
    PAN = "PAN"
    ROUTING = "ROUTING"
    SCENE = "SCENE"
    MUTE = "MUTE"

    def __str__(self) -> str:
        """
        Retorna a representação textual do tipo da ação.
        """
        return self.value

