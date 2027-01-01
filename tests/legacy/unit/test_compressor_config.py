"""
==========================================================
Audio Copilot 

test_compressor_config.py

Testes unitários do modelo CompressorConfig.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.models.compressor_config import CompressorConfig


class TestCompressorConfig:
    """
    Testes do modelo CompressorConfig.
    """

    def test_create_compressor(self):

        compressor = CompressorConfig()

        assert compressor is not None

    def test_default_values(self):

        compressor = CompressorConfig()

        assert compressor.enabled is False
        assert compressor.threshold == -20.0
        assert compressor.ratio == 2.0
        assert compressor.attack == 10.0
        assert compressor.release == 100.0
        assert compressor.makeup_gain == 0.0

    def test_custom_values(self):

        compressor = CompressorConfig(
            enabled=True,
            threshold=-18.0,
            ratio=4.0,
            attack=25.0,
            release=250.0,
            makeup_gain=3.0,
        )

        assert compressor.enabled is True
        assert compressor.threshold == -18.0
        assert compressor.ratio == 4.0
        assert compressor.attack == 25.0
        assert compressor.release == 250.0
        assert compressor.makeup_gain == 3.0

    def test_is_enabled(self):

        compressor = CompressorConfig(
            enabled=True,
        )

        assert compressor.is_enabled is True
        assert compressor.is_disabled is False

    def test_is_disabled(self):

        compressor = CompressorConfig()

        assert compressor.is_disabled is True
        assert compressor.is_enabled is False

    def test_reset(self):

        compressor = CompressorConfig(
            enabled=True,
            threshold=-10.0,
            ratio=6.0,
            attack=40.0,
            release=300.0,
            makeup_gain=5.0,
        )

        compressor.reset()

        assert compressor.enabled is False
        assert compressor.threshold == -20.0
        assert compressor.ratio == 2.0
        assert compressor.attack == 10.0
        assert compressor.release == 100.0
        assert compressor.makeup_gain == 0.0

    def test_to_dict(self):

        compressor = CompressorConfig(
            enabled=True,
            threshold=-15.0,
            ratio=3.0,
            attack=20.0,
            release=180.0,
            makeup_gain=2.5,
        )

        data = compressor.to_dict()

        assert data["enabled"] is True
        assert data["threshold"] == -15.0
        assert data["ratio"] == 3.0
        assert data["attack"] == 20.0
        assert data["release"] == 180.0
        assert data["makeup_gain"] == 2.5

    def test_to_dict_contains_expected_keys(self):

        compressor = CompressorConfig()

        data = compressor.to_dict()

        expected = {
            "enabled",
            "threshold",
            "ratio",
            "attack",
            "release",
            "makeup_gain",
        }

        assert set(data.keys()) == expected

    def test_from_dict(self):

        data = {
            "enabled": True,
            "threshold": -12.0,
            "ratio": 5.0,
            "attack": 15.0,
            "release": 220.0,
            "makeup_gain": 4.0,
        }

        compressor = CompressorConfig.from_dict(data)

        assert compressor.enabled is True
        assert compressor.threshold == -12.0
        assert compressor.ratio == 5.0
        assert compressor.attack == 15.0
        assert compressor.release == 220.0
        assert compressor.makeup_gain == 4.0

    def test_from_dict_with_defaults(self):

        compressor = CompressorConfig.from_dict({})

        assert compressor.enabled is False
        assert compressor.threshold == -20.0
        assert compressor.ratio == 2.0
        assert compressor.attack == 10.0
        assert compressor.release == 100.0
        assert compressor.makeup_gain == 0.0



