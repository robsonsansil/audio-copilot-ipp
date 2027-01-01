"""
==========================================================
Audio Copilot 

test_mixer_config.py

Testes unitários do modelo MixerConfig.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.models.aux_config import AuxConfig
from ai.models.channel_config import ChannelConfig
from ai.models.fx_config import FXConfig
from ai.models.mixer_config import MixerConfig


class TestMixerConfig:
    """
    Testes do modelo MixerConfig.
    """

    def test_create_mixer(self):

        mixer = MixerConfig()

        assert mixer is not None

    def test_default_values(self):

        mixer = MixerConfig()

        assert mixer.name == "Untitled"
        assert mixer.scene == ""
        assert mixer.sample_rate == 48000
        assert mixer.main_lr_enabled is True
        assert mixer.main_lr_level == 0.0
        assert mixer.channels == []
        assert mixer.auxes == []
        assert mixer.fxs == []

    def test_add_channel(self):

        mixer = MixerConfig()

        channel = ChannelConfig(
            number=1,
            name="Pastor",
        )

        mixer.add_channel(channel)

        assert mixer.channel_count == 1
        assert mixer.channels[0] == channel

    def test_add_aux(self):

        mixer = MixerConfig()

        aux = AuxConfig(
            number=1,
            name="Monitor",
        )

        mixer.add_aux(aux)

        assert mixer.aux_count == 1
        assert mixer.auxes[0] == aux

    def test_add_fx(self):

        mixer = MixerConfig()

        fx = FXConfig(
            number=1,
            name="Hall",
        )

        mixer.add_fx(fx)

        assert mixer.fx_count == 1
        assert mixer.fxs[0] == fx

    def test_get_channel(self):

        mixer = MixerConfig()

        channel = ChannelConfig(
            number=5,
            name="Voz",
        )

        mixer.add_channel(channel)

        assert mixer.get_channel(5) == channel

    def test_get_channel_not_found(self):

        mixer = MixerConfig()

        assert mixer.get_channel(99) is None

    def test_find_channel(self):

        mixer = MixerConfig()

        channel = ChannelConfig(
            number=2,
            name="Violão",
        )

        mixer.add_channel(channel)

        assert mixer.find_channel("Violão") == channel

    def test_find_channel_ignore_case(self):

        mixer = MixerConfig()

        channel = ChannelConfig(
            number=3,
            name="Baixo",
        )

        mixer.add_channel(channel)

        assert mixer.find_channel("baixo") == channel
        assert mixer.find_channel("BAIXO") == channel

    def test_find_channel_not_found(self):

        mixer = MixerConfig()

        assert mixer.find_channel("Piano") is None

    def test_clear(self):

        mixer = MixerConfig()

        mixer.add_channel(
            ChannelConfig(
                number=1,
                name="Voz",
            )
        )

        mixer.add_aux(
            AuxConfig(
                number=1,
                name="Monitor",
            )
        )

        mixer.add_fx(
            FXConfig(
                number=1,
                name="Hall",
            )
        )

        mixer.clear()

        assert mixer.channel_count == 0
        assert mixer.aux_count == 0
        assert mixer.fx_count == 0

    def test_to_dict(self):

        mixer = MixerConfig(
            name="Culto Domingo",
            scene="Cena 01",
        )

        mixer.add_channel(
            ChannelConfig(
                number=1,
                name="Pastor",
            )
        )

        data = mixer.to_dict()

        assert data["name"] == "Culto Domingo"
        assert data["scene"] == "Cena 01"
        assert data["sample_rate"] == 48000
        assert data["main_lr_enabled"] is True
        assert data["main_lr_level"] == 0.0
        assert len(data["channels"]) == 1
        assert data["auxes"] == []
        assert data["fxs"] == []

    def test_to_dict_contains_expected_keys(self):

        mixer = MixerConfig()

        data = mixer.to_dict()

        expected = {
            "name",
            "scene",
            "sample_rate",
            "main_lr_enabled",
            "main_lr_level",
            "channels",
            "auxes",
            "fxs",
        }

        assert set(data.keys()) == expected

    def test_len(self):

        mixer = MixerConfig()

        mixer.add_channel(
            ChannelConfig(
                number=1,
                name="Pastor",
            )
        )

        mixer.add_channel(
            ChannelConfig(
                number=2,
                name="Violão",
            )
        )

        assert len(mixer) == 2

    def test_iter(self):

        mixer = MixerConfig()

        mixer.add_channel(
            ChannelConfig(
                number=1,
                name="Pastor",
            )
        )

        mixer.add_channel(
            ChannelConfig(
                number=2,
                name="Violão",
            )
        )

        names = [
            channel.name
            for channel in mixer
        ]

        assert names == [
            "Pastor",
            "Violão",
        ]



