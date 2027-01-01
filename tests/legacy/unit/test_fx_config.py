"""
==========================================================
Audio Copilot 

test_fx_config.py

Testes unitários do modelo FXConfig.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.models.fx_config import FXConfig


class TestFXConfig:
    """
    Testes do modelo FXConfig.
    """

    def test_create_fx(self):

        fx = FXConfig(
            number=1,
            name="Hall Reverb",
        )

        assert fx is not None

    def test_default_values(self):

        fx = FXConfig(
            number=1,
            name="Hall Reverb",
        )

        assert fx.number == 1
        assert fx.name == "Hall Reverb"
        assert fx.enabled is True
        assert fx.mute is False
        assert fx.send_level == 0.0
        assert fx.return_level == 0.0
        assert fx.peak == -120.0
        assert fx.send_to_monitor is False

    def test_custom_values(self):

        fx = FXConfig(
            number=2,
            name="Delay",
            enabled=False,
            mute=True,
            send_level=-8.0,
            return_level=-5.0,
            peak=-6.0,
            send_to_monitor=True,
        )

        assert fx.number == 2
        assert fx.name == "Delay"
        assert fx.enabled is False
        assert fx.mute is True
        assert fx.send_level == -8.0
        assert fx.return_level == -5.0
        assert fx.peak == -6.0
        assert fx.send_to_monitor is True

    def test_display_name(self):

        fx = FXConfig(
            number=3,
            name="Plate",
        )

        assert fx.display_name == "FX 3 - Plate"

    def test_has_signal(self):

        fx = FXConfig(
            number=1,
            name="Reverb",
            peak=-12.0,
        )

        assert fx.has_signal is True

    def test_has_no_signal(self):

        fx = FXConfig(
            number=1,
            name="Reverb",
        )

        assert fx.has_signal is False

    def test_is_clipping(self):

        fx = FXConfig(
            number=1,
            name="Delay",
            peak=0.0,
        )

        assert fx.is_clipping is True

    def test_is_not_clipping(self):

        fx = FXConfig(
            number=1,
            name="Delay",
            peak=-2.0,
        )

        assert fx.is_clipping is False

    def test_headroom(self):

        fx = FXConfig(
            number=1,
            name="Reverb",
            peak=-7.5,
        )

        assert fx.headroom == 7.5

    def test_reset(self):

        fx = FXConfig(
            number=1,
            name="Hall",
            enabled=False,
            mute=True,
            send_level=-12.0,
            return_level=-8.0,
            peak=-1.0,
            send_to_monitor=True,
        )

        fx.reset()

        assert fx.enabled is True
        assert fx.mute is False
        assert fx.send_level == 0.0
        assert fx.return_level == 0.0
        assert fx.peak == -120.0
        assert fx.send_to_monitor is False

    def test_to_dict(self):

        fx = FXConfig(
            number=2,
            name="Delay",
            enabled=False,
            mute=True,
            send_level=-5.0,
            return_level=-3.0,
            peak=-9.0,
            send_to_monitor=True,
        )

        data = fx.to_dict()

        assert data["number"] == 2
        assert data["name"] == "Delay"
        assert data["enabled"] is False
        assert data["mute"] is True
        assert data["send_level"] == -5.0
        assert data["return_level"] == -3.0
        assert data["peak"] == -9.0
        assert data["send_to_monitor"] is True

    def test_to_dict_contains_expected_keys(self):

        fx = FXConfig(
            number=1,
            name="FX",
        )

        data = fx.to_dict()

        expected = {
            "number",
            "name",
            "enabled",
            "mute",
            "send_level",
            "return_level",
            "peak",
            "send_to_monitor",
        }

        assert set(data.keys()) == expected

    def test_from_dict(self):

        data = {
            "number": 4,
            "name": "Hall",
            "enabled": False,
            "mute": True,
            "send_level": -6.0,
            "return_level": -4.0,
            "peak": -10.0,
            "send_to_monitor": True,
        }

        fx = FXConfig.from_dict(data)

        assert fx.number == 4
        assert fx.name == "Hall"
        assert fx.enabled is False
        assert fx.mute is True
        assert fx.send_level == -6.0
        assert fx.return_level == -4.0
        assert fx.peak == -10.0
        assert fx.send_to_monitor is True

    def test_from_dict_with_defaults(self):

        fx = FXConfig.from_dict(
            {
                "number": 1,
                "name": "Reverb",
            }
        )

        assert fx.number == 1
        assert fx.name == "Reverb"
        assert fx.enabled is True
        assert fx.mute is False
        assert fx.send_level == 0.0
        assert fx.return_level == 0.0
        assert fx.peak == -120.0
        assert fx.send_to_monitor is False



