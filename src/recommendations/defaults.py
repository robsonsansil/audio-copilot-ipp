"""
Audio Copilot 
Default Recommendation Profiles

Perfis padrão utilizados pelo Recommendation Registry.
"""

from audio.aux_send import AuxSend
from audio.eq import Equalizer

from checklist.channel_type import ChannelType

from recommendations.profile import RecommendationProfile


DEFAULT_AUX = [
    AuxSend(
        bus=1,
        enabled=True,
        muted=False,
        pre_fader=True,
        level=0.0,
    )
]


DEFAULT_PROFILES: dict[
    ChannelType,
    RecommendationProfile,
] = {

    ChannelType.UNKNOWN: RecommendationProfile(
        name="Desconhecido",
        eq_enabled=False,
        eq=Equalizer(),
    ),

    ChannelType.VOCAL: RecommendationProfile(
        name="Vocal",
        hpf_enabled=True,
        hpf_frequency=100.0,
        compressor_enabled=True,
        gate_enabled=True,
        eq_enabled=True,
        eq=Equalizer(),
        aux_sends=DEFAULT_AUX.copy(),
    ),

    ChannelType.PULPIT: RecommendationProfile(
        name="Púlpito",
        hpf_enabled=True,
        hpf_frequency=100.0,
        compressor_enabled=True,
        gate_enabled=False,
        eq_enabled=True,
        eq=Equalizer(),
        aux_sends=DEFAULT_AUX.copy(),
    ),

    ChannelType.ACOUSTIC_GUITAR: RecommendationProfile(
        name="Violão",
        hpf_enabled=True,
        hpf_frequency=80.0,
        compressor_enabled=True,
        eq_enabled=True,
        eq=Equalizer(),
        aux_sends=DEFAULT_AUX.copy(),
    ),

    ChannelType.ELECTRIC_GUITAR: RecommendationProfile(
        name="Guitarra",
        hpf_enabled=True,
        hpf_frequency=80.0,
        compressor_enabled=False,
        eq_enabled=True,
        eq=Equalizer(),
        aux_sends=DEFAULT_AUX.copy(),
    ),

    ChannelType.BASS: RecommendationProfile(
        name="Baixo",
        hpf_enabled=False,
        compressor_enabled=True,
        eq_enabled=True,
        eq=Equalizer(),
        aux_sends=DEFAULT_AUX.copy(),
    ),

    ChannelType.KEYBOARD: RecommendationProfile(
        name="Teclado",
        hpf_enabled=True,
        hpf_frequency=80.0,
        compressor_enabled=False,
        eq_enabled=True,
        eq=Equalizer(),
        aux_sends=DEFAULT_AUX.copy(),
    ),

    ChannelType.CAJON: RecommendationProfile(
        name="Cajón",
        hpf_enabled=True,
        hpf_frequency=60.0,
        compressor_enabled=True,
        gate_enabled=False,
        eq_enabled=True,
        eq=Equalizer(),
        aux_sends=DEFAULT_AUX.copy(),
    ),

    ChannelType.DRUM: RecommendationProfile(
        name="Bateria",
        hpf_enabled=True,
        hpf_frequency=60.0,
        compressor_enabled=True,
        gate_enabled=True,
        eq_enabled=True,
        eq=Equalizer(),
        aux_sends=DEFAULT_AUX.copy(),
    ),

    ChannelType.PLAYBACK: RecommendationProfile(
        name="Playback",
        hpf_enabled=False,
        compressor_enabled=False,
        eq_enabled=True,
        eq=Equalizer(),
        aux_sends=DEFAULT_AUX.copy(),
    ),

    ChannelType.CLICK: RecommendationProfile(
        name="Click",
        hpf_enabled=False,
        compressor_enabled=False,
        eq_enabled=True,
        eq=Equalizer(),
        aux_sends=DEFAULT_AUX.copy(),
    ),

    ChannelType.MEDIA: RecommendationProfile(
        name="Multimídia",
        hpf_enabled=False,
        compressor_enabled=False,
        eq_enabled=True,
        eq=Equalizer(),
        aux_sends=DEFAULT_AUX.copy(),
    ),

    ChannelType.AMBIENT: RecommendationProfile(
        name="Microfone Ambiente",
        hpf_enabled=True,
        hpf_frequency=100.0,
        compressor_enabled=False,
        gate_enabled=False,
        phantom_enabled=True,
        eq_enabled=True,
        eq=Equalizer(),
        aux_sends=DEFAULT_AUX.copy(),
    ),
}


