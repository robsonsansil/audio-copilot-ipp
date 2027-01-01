"""
==========================================================
Audio Copilot 

test_gate_config.py

Testes unitários do modelo GateConfig.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.models.gate_config import GateConfig


class TestGateConfig:
    """
    Testes do modelo GateConfig.
    """

    def test_create_gate(self):

        gate = GateConfig()

        assert gate is not None

    def test_default_values(self):

        gate = GateConfig()

        assert gate.enabled is False
        assert gate.threshold == -60.0
        assert gate.attack == 5.0
        assert gate.hold == 100.0
        assert gate.release == 300.0
        assert gate.depth == 80.0

    def test_custom_values(self):

        gate = GateConfig(
            enabled=True,
            threshold=-35.0,
            attack=10.0,
            hold=80.0,
            release=200.0,
            depth=60.0,
        )

        assert gate.enabled is True
        assert gate.threshold == -35.0
        assert gate.attack == 10.0
        assert gate.hold == 80.0
        assert gate.release == 200.0
        assert gate.depth == 60.0

    def test_is_open(self):

        gate = GateConfig(
            enabled=True,
        )

        assert gate.is_open is True
        assert gate.is_closed is False

    def test_is_closed(self):

        gate = GateConfig()

        assert gate.is_closed is True
        assert gate.is_open is False

    def test_reset(self):

        gate = GateConfig(
            enabled=True,
            threshold=-30.0,
            attack=20.0,
            hold=50.0,
            release=150.0,
            depth=40.0,
        )

        gate.reset()

        assert gate.enabled is False
        assert gate.threshold == -60.0
        assert gate.attack == 5.0
        assert gate.hold == 100.0
        assert gate.release == 300.0
        assert gate.depth == 80.0

    def test_to_dict(self):

        gate = GateConfig(
            enabled=True,
            threshold=-25.0,
            attack=8.0,
            hold=90.0,
            release=180.0,
            depth=70.0,
        )

        data = gate.to_dict()

        assert data["enabled"] is True
        assert data["threshold"] == -25.0
        assert data["attack"] == 8.0
        assert data["hold"] == 90.0
        assert data["release"] == 180.0
        assert data["depth"] == 70.0

    def test_to_dict_contains_expected_keys(self):

        gate = GateConfig()

        data = gate.to_dict()

        expected = {
            "enabled",
            "threshold",
            "attack",
            "hold",
            "release",
            "depth",
        }

        assert set(data.keys()) == expected

    def test_from_dict(self):

        data = {
            "enabled": True,
            "threshold": -40.0,
            "attack": 15.0,
            "hold": 120.0,
            "release": 250.0,
            "depth": 55.0,
        }

        gate = GateConfig.from_dict(data)

        assert gate.enabled is True
        assert gate.threshold == -40.0
        assert gate.attack == 15.0
        assert gate.hold == 120.0
        assert gate.release == 250.0
        assert gate.depth == 55.0

    def test_from_dict_with_defaults(self):

        gate = GateConfig.from_dict({})

        assert gate.enabled is False
        assert gate.threshold == -60.0
        assert gate.attack == 5.0
        assert gate.hold == 100.0
        assert gate.release == 300.0
        assert gate.depth == 80.0



