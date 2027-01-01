"""
Audio Copilot
Tests - ActionType

M2.1 — Models

Testes unitários da enumeração oficial ActionType.
"""

from __future__ import annotations

from action_engine.models.action_type import ActionType


def test_all_action_types_exist():
    """Todos os tipos oficiais devem existir."""

    expected = {
        "GAIN",
        "EQ",
        "COMPRESSOR",
        "GATE",
        "HPF",
        "LPF",
        "AUX",
        "FX",
        "PAN",
        "ROUTING",
        "SCENE",
        "MUTE",
    }

    assert {item.name for item in ActionType} == expected


def test_enum_values():
    """Os valores da enumeração devem ser iguais aos nomes."""

    assert ActionType.GAIN.value == "GAIN"
    assert ActionType.EQ.value == "EQ"
    assert ActionType.COMPRESSOR.value == "COMPRESSOR"
    assert ActionType.GATE.value == "GATE"
    assert ActionType.HPF.value == "HPF"
    assert ActionType.LPF.value == "LPF"
    assert ActionType.AUX.value == "AUX"
    assert ActionType.FX.value == "FX"
    assert ActionType.PAN.value == "PAN"
    assert ActionType.ROUTING.value == "ROUTING"
    assert ActionType.SCENE.value == "SCENE"
    assert ActionType.MUTE.value == "MUTE"


def test_string_representation():
    """A representação textual deve retornar o valor da enumeração."""

    assert str(ActionType.GAIN) == "GAIN"
    assert str(ActionType.HPF) == "HPF"
    assert str(ActionType.SCENE) == "SCENE"
    assert str(ActionType.MUTE) == "MUTE"


def test_enum_lookup():
    """A enumeração deve permitir acesso pelo nome."""

    assert ActionType["GAIN"] is ActionType.GAIN
    assert ActionType["EQ"] is ActionType.EQ
    assert ActionType["HPF"] is ActionType.HPF
    assert ActionType["SCENE"] is ActionType.SCENE


def test_enum_count():
    """A quantidade de tipos oficiais deve permanecer estável."""

    assert len(ActionType) == 12


def test_repr():
    """A representação padrão deve conter o nome da enumeração."""

    assert "ActionType.GAIN" in repr(ActionType.GAIN)


