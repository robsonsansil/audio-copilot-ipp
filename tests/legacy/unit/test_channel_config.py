"""
==========================================================
Audio Copilot 

test_channel_config.py

Testes unitários do modelo ChannelConfig.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.models.aux_config import AuxConfig
from ai.models.channel_config import ChannelConfig
from ai.models.fx_config import FXConfig


class TestChannelConfig:
    """
    Testes do modelo ChannelConfig.
    """

    def test_create_channel(self):

        channel = ChannelConfig(
            number=1,
            name="Vocal",
        )

        assert channel.number == 1
        assert channel.name == "Vocal"

    def test_default_values(self):

        channel = ChannelConfig(
            number=1,
            name="Vocal",
        )

        assert channel.enabled is True
        assert channel.mute is False
        assert channel.solo is False
        assert channel.phantom is False
        assert channel.gain == 0.0
        assert channel.peak == -120.0
        assert channel.lr is True

    def test_display_name(self):

        channel = ChannelConfig(
            number=5,
            name="SM58"
        )

        assert channel.display_name == "CH 05 - SM58"

    def test_has_signal_false(self):

        channel = ChannelConfig(
            number=1,
            name="Vocal",
            peak=-120.0,
        )

        assert channel.has_signal is False

    def test_has_signal_true(self):

        channel = ChannelConfig(
            number=1,
            name="Vocal",
            peak=-18.0,
        )

        assert channel.has_signal is True

    def test_is_clipping_false(self):

        channel = ChannelConfig(
            number=1,
            name="Vocal",
            peak=-2.0,
        )

        assert channel.is_clipping is False

    def test_is_clipping_true(self):

        channel = ChannelConfig(
            number=1,
            name="Vocal",
            peak=0.5,
        )

        assert channel.is_clipping is True

    def test_headroom(self):

        channel = ChannelConfig(
            number=1,
            name="Vocal",
            peak=-9.5,
        )

        assert channel.headroom == 9.5

    def test_add_aux(self):

        channel = ChannelConfig(
            number=1,
            name="Vocal",
        )

        aux = AuxConfig(
            number=1,
            name="Monitor 1",
        )

        channel.add_aux(aux)

        assert len(channel.auxes) == 1
        assert channel.auxes[0] == aux

    def test_add_fx(self):

        channel = ChannelConfig(
            number=1,
            name="Vocal",
        )

        fx = FXConfig(
            number=1,
            name="Reverb",
        )

        channel.add_fx(fx)

        assert len(channel.fxs) == 1
        assert channel.fxs[0] == fx

    def test_groups_default(self):

        channel = ChannelConfig(
            number=1,
            name="Vocal",
        )

        assert channel.groups == []

    def test_auxes_default(self):

        channel = ChannelConfig(
            number=1,
            name="Vocal",
        )

        assert channel.auxes == []

    def test_fxs_default(self):

        channel = ChannelConfig(
            number=1,
            name="Vocal",
        )

        assert channel.fxs == []

    def test_to_dict(self):

        channel = ChannelConfig(
            number=3,
            name="Violão",
            gain=18.0,
            peak=-8.0,
        )

        data = channel.to_dict()

        assert data["number"] == 3
        assert data["name"] == "Violão"
        assert data["gain"] == 18.0
        assert data["peak"] == -8.0

    def test_to_dict_contains_expected_keys(self):

        channel = ChannelConfig(
            number=1,
            name="Vocal",
        )

        data = channel.to_dict()

        expected = {
            "number",
            "name",
            "input_type",
            "source",
            "enabled",
            "mute",
            "solo",
            "phantom",
            "gain",
            "peak",
            "hpf_enabled",
            "hpf_frequency",
            "lpf_enabled",
            "lpf_frequency",
            "gate",
            "compressor",
            "lr",
            "groups",
            "auxes",
            "fxs",
        }

        assert expected == set(data.keys())



