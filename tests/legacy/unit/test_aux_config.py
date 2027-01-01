"""
==========================================================
Audio Copilot 

test_aux_config.py

Testes unitários do modelo AuxConfig.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.models.aux_config import AuxConfig


class TestAuxConfig:
    """
    Testes do modelo AuxConfig.
    """

    def test_create_aux(self):

        aux = AuxConfig(
            number=1,
            name="Monitor 1",
        )

        assert aux is not None

    def test_default_values(self):

        aux = AuxConfig(
            number=1,
            name="Monitor 1",
        )

        assert aux.number == 1
        assert aux.name == "Monitor 1"
        assert aux.enabled is True
        assert aux.mute is False
        assert aux.level == 0.0
        assert aux.pre_fader is True
        assert aux.stereo is False
        assert aux.peak == -120.0

    def test_custom_values(self):

        aux = AuxConfig(
            number=2,
            name="In Ear",
            enabled=False,
            mute=True,
            level=-8.0,
            pre_fader=False,
            stereo=True,
            peak=-6.0,
        )

        assert aux.number == 2
        assert aux.name == "In Ear"
        assert aux.enabled is False
        assert aux.mute is True
        assert aux.level == -8.0
        assert aux.pre_fader is False
        assert aux.stereo is True
        assert aux.peak == -6.0

    def test_display_name(self):

        aux = AuxConfig(
            number=3,
            name="Monitor Voz",
        )

        assert aux.display_name == "AUX 3 - Monitor Voz"

    def test_has_signal(self):

        aux = AuxConfig(
            number=1,
            name="Aux",
            peak=-12.0,
        )

        assert aux.has_signal is True

    def test_has_no_signal(self):

        aux = AuxConfig(
            number=1,
            name="Aux",
        )

        assert aux.has_signal is False

    def test_is_clipping(self):

        aux = AuxConfig(
            number=1,
            name="Aux",
            peak=0.0,
        )

        assert aux.is_clipping is True

    def test_is_not_clipping(self):

        aux = AuxConfig(
            number=1,
            name="Aux",
            peak=-3.0,
        )

        assert aux.is_clipping is False

    def test_headroom(self):

        aux = AuxConfig(
            number=1,
            name="Aux",
            peak=-8.5,
        )

        assert aux.headroom == 8.5

    def test_reset(self):

        aux = AuxConfig(
            number=1,
            name="Monitor",
            enabled=False,
            mute=True,
            level=-15.0,
            pre_fader=False,
            stereo=True,
            peak=-2.0,
        )

        aux.reset()

        assert aux.enabled is True
        assert aux.mute is False
        assert aux.level == 0.0
        assert aux.pre_fader is True
        assert aux.stereo is False
        assert aux.peak == -120.0

    def test_to_dict(self):

        aux = AuxConfig(
            number=2,
            name="Monitor",
            enabled=False,
            mute=True,
            level=-6.0,
            pre_fader=False,
            stereo=True,
            peak=-10.0,
        )

        data = aux.to_dict()

        assert data["number"] == 2
        assert data["name"] == "Monitor"
        assert data["enabled"] is False
        assert data["mute"] is True
        assert data["level"] == -6.0
        assert data["pre_fader"] is False
        assert data["stereo"] is True
        assert data["peak"] == -10.0

    def test_to_dict_contains_expected_keys(self):

        aux = AuxConfig(
            number=1,
            name="Aux",
        )

        data = aux.to_dict()

        expected = {
            "number",
            "name",
            "enabled",
            "mute",
            "level",
            "pre_fader",
            "stereo",
            "peak",
        }

        assert set(data.keys()) == expected

    def test_from_dict(self):

        data = {
            "number": 5,
            "name": "Monitor Bateria",
            "enabled": False,
            "mute": True,
            "level": -4.5,
            "pre_fader": False,
            "stereo": True,
            "peak": -9.0,
        }

        aux = AuxConfig.from_dict(data)

        assert aux.number == 5
        assert aux.name == "Monitor Bateria"
        assert aux.enabled is False
        assert aux.mute is True
        assert aux.level == -4.5
        assert aux.pre_fader is False
        assert aux.stereo is True
        assert aux.peak == -9.0

    def test_from_dict_with_defaults(self):

        aux = AuxConfig.from_dict(
            {
                "number": 1,
                "name": "Auxiliar",
            }
        )

        assert aux.number == 1
        assert aux.name == "Auxiliar"
        assert aux.enabled is True
        assert aux.mute is False
        assert aux.level == 0.0
        assert aux.pre_fader is True
        assert aux.stereo is False
        assert aux.peak == -120.0



