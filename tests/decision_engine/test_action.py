"""
Testes para action.py
"""

from __future__ import annotations

import pytest

from src.decision_engine.action import Action


def test_action_values() -> None:
    """
    Verifica alguns valores das ações.
    """

    assert Action.NONE.value == "NONE"
    assert Action.MUTE.value == "MUTE"
    assert Action.UNMUTE.value == "UNMUTE"
    assert Action.GAIN_UP.value == "GAIN_UP"
    assert Action.ROUTE_INPUT.value == "ROUTE_INPUT"
    assert Action.NOTIFY_OPERATOR.value == "NOTIFY_OPERATOR"


def test_audio_actions() -> None:
    """
    Todas as ações de áudio devem pertencer à categoria correta.
    """

    audio_actions = [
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
    ]

    assert all(action.is_audio for action in audio_actions)


def test_processing_actions() -> None:
    """
    Todas as ações de processamento devem pertencer à categoria correta.
    """

    processing_actions = [
        Action.ENABLE_EQ,
        Action.DISABLE_EQ,
        Action.ENABLE_COMPRESSOR,
        Action.DISABLE_COMPRESSOR,
        Action.ENABLE_GATE,
        Action.DISABLE_GATE,
    ]

    assert all(action.is_processing for action in processing_actions)


def test_routing_actions() -> None:
    """
    Todas as ações de roteamento devem pertencer à categoria correta.
    """

    routing_actions = [
        Action.ROUTE_INPUT,
        Action.ROUTE_OUTPUT,
        Action.SEND_TO_AUX,
    ]

    assert all(action.is_routing for action in routing_actions)


def test_system_actions() -> None:
    """
    Todas as ações de sistema devem pertencer à categoria correta.
    """

    system_actions = [
        Action.STORE_SCENE,
        Action.RECALL_SCENE,
        Action.START_MONITORING,
        Action.STOP_MONITORING,
        Action.NOTIFY_OPERATOR,
    ]

    assert all(action.is_system for action in system_actions)


def test_audio_action_is_not_processing() -> None:
    """
    Uma ação de áudio não pode ser de processamento.
    """

    assert not Action.MUTE.is_processing
    assert not Action.GAIN_UP.is_processing


def test_processing_action_is_not_audio() -> None:
    """
    Uma ação de processamento não pode ser de áudio.
    """

    assert not Action.ENABLE_EQ.is_audio
    assert not Action.DISABLE_GATE.is_audio


def test_routing_action_is_not_system() -> None:
    """
    Uma ação de roteamento não pode ser de sistema.
    """

    assert not Action.ROUTE_INPUT.is_system
    assert not Action.SEND_TO_AUX.is_system


def test_string_conversion() -> None:
    """
    Conversão para string.
    """

    assert str(Action.MUTE) == "MUTE"
    assert str(Action.UNMUTE) == "UNMUTE"
    assert str(Action.NOTIFY_OPERATOR) == "NOTIFY_OPERATOR"


def test_lookup_by_value() -> None:
    """
    Lookup pelo valor textual.
    """

    assert Action("MUTE") is Action.MUTE
    assert Action("GAIN_UP") is Action.GAIN_UP
    assert Action("ROUTE_OUTPUT") is Action.ROUTE_OUTPUT
    assert Action("NOTIFY_OPERATOR") is Action.NOTIFY_OPERATOR


def test_lookup_invalid_value() -> None:
    """
    Valor inválido deve gerar ValueError.
    """

    with pytest.raises(ValueError):
        Action("INVALID_ACTION")


def test_total_actions() -> None:
    """
    Garante que nenhuma ação seja removida acidentalmente.
    """

    assert len(Action) == 25


