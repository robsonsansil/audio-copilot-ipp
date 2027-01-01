"""
action.py

Define as ações suportadas pelo Decision Engine.

Uma Action representa uma intenção de alto nível produzida pelo
Decision Engine. Ela descreve "o que" deverá ser executado, mas não
define "como" a execução ocorrerá.

A tradução da ação para comandos específicos de cada fabricante é
responsabilidade das camadas posteriores da plataforma (Safety Engine,
Drivers, Console API etc.).

Este módulo é totalmente independente de qualquer fabricante.
"""

from __future__ import annotations

from enum import Enum


class Action(str, Enum):
    """
    Ações de alto nível produzidas pelo Decision Engine.
    """

    # ==========================================================
    # ÁUDIO
    # ==========================================================

    NONE = "NONE"

    MUTE = "MUTE"
    UNMUTE = "UNMUTE"

    GAIN_UP = "GAIN_UP"
    GAIN_DOWN = "GAIN_DOWN"

    FADER_UP = "FADER_UP"
    FADER_DOWN = "FADER_DOWN"

    PAN_LEFT = "PAN_LEFT"
    PAN_RIGHT = "PAN_RIGHT"

    PHANTOM_ON = "PHANTOM_ON"
    PHANTOM_OFF = "PHANTOM_OFF"

    # ==========================================================
    # PROCESSAMENTO
    # ==========================================================

    ENABLE_EQ = "ENABLE_EQ"
    DISABLE_EQ = "DISABLE_EQ"

    ENABLE_COMPRESSOR = "ENABLE_COMPRESSOR"
    DISABLE_COMPRESSOR = "DISABLE_COMPRESSOR"

    ENABLE_GATE = "ENABLE_GATE"
    DISABLE_GATE = "DISABLE_GATE"

    # ==========================================================
    # ROTEAMENTO
    # ==========================================================

    ROUTE_INPUT = "ROUTE_INPUT"
    ROUTE_OUTPUT = "ROUTE_OUTPUT"

    SEND_TO_AUX = "SEND_TO_AUX"

    # ==========================================================
    # SISTEMA
    # ==========================================================

    STORE_SCENE = "STORE_SCENE"
    RECALL_SCENE = "RECALL_SCENE"

    START_MONITORING = "START_MONITORING"
    STOP_MONITORING = "STOP_MONITORING"

    NOTIFY_OPERATOR = "NOTIFY_OPERATOR"

    # ==========================================================
    # CATEGORIAS
    # ==========================================================

    @property
    def is_audio(self) -> bool:
        """
        Indica se a ação pertence à categoria de áudio.
        """

        return self in {
            Action.NONE,
            Action.MUTE,
            Action.UNMUTE,
            Action.GAIN_UP,
            Action.GAIN_DOWN,
            Action.FADER_UP,
            Action.FADER_DOWN,
            Action.PAN_LEFT,
            Action.PAN_RIGHT,
            Action.PHANTOM_ON,
            Action.PHANTOM_OFF,
        }

    @property
    def is_processing(self) -> bool:
        """
        Indica se a ação pertence ao processamento de sinal.
        """

        return self in {
            Action.ENABLE_EQ,
            Action.DISABLE_EQ,
            Action.ENABLE_COMPRESSOR,
            Action.DISABLE_COMPRESSOR,
            Action.ENABLE_GATE,
            Action.DISABLE_GATE,
        }

    @property
    def is_routing(self) -> bool:
        """
        Indica se a ação pertence ao roteamento.
        """

        return self in {
            Action.ROUTE_INPUT,
            Action.ROUTE_OUTPUT,
            Action.SEND_TO_AUX,
        }

    @property
    def is_system(self) -> bool:
        """
        Indica se a ação pertence ao sistema.
        """

        return self in {
            Action.STORE_SCENE,
            Action.RECALL_SCENE,
            Action.START_MONITORING,
            Action.STOP_MONITORING,
            Action.NOTIFY_OPERATOR,
        }

    def __str__(self) -> str:
        return self.value

