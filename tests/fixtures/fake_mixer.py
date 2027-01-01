"""
Audio Copilot 

Fake Mixer

Factory utilizada pelos testes para criar mesas
totalmente em memória.
"""

from __future__ import annotations

from copy import deepcopy

from audio.aux_send import AuxSend
from audio.channel import Channel
from audio.compressor import Compressor
from audio.eq import Equalizer
from audio.gate import Gate
from audio.hpf import HighPassFilter
from audio.lpf import LowPassFilter
from audio.mixer import Mixer
from audio.phantom import PhantomPower

from checklist.channel_type import ChannelType


class FakeMixer:
    """
    Factory utilizada pelos testes.
    """

    # ==========================================================
    # Infraestrutura
    # ==========================================================

    @staticmethod
    def empty() -> Mixer:
        """
        Retorna uma mesa vazia.
        """

        return Mixer(
            model="Soundcraft Ui24R",
            firmware="3.6",
        )

    @staticmethod
    def clone(
        mixer: Mixer,
    ) -> Mixer:
        """
        Cria uma cópia profunda da mesa.
        """

        return deepcopy(mixer)

    # ==========================================================
    # Auxiliares
    # ==========================================================

    @staticmethod
    def _add_default_aux(
        channel: Channel,
    ) -> None:
        """
        Adiciona o AUX padrão utilizado
        pelos testes.
        """

        channel.add_aux_send(
                AuxSend(
                    bus=1,
                    enabled=True,
                    muted=False,
                    pre_fader=True,
                    level=0.0,
            )
        )

    @staticmethod
    def _create_channel(
        *,
        index: int,
        name: str,
        channel_type: ChannelType,
    ) -> Channel:
        """
        Cria um canal completamente inicializado.
        """

        channel = Channel(
            index=index,
            name=name,
            type=channel_type,
        )

        channel.hpf = HighPassFilter()
        channel.lpf = LowPassFilter()
        channel.eq = Equalizer()
        channel.gate = Gate()
        channel.compressor = Compressor()
        channel.phantom = PhantomPower()

        FakeMixer._add_default_aux(channel)

        return channel

    # ==========================================================
    # Canal personalizado
    # ==========================================================

    @staticmethod
    def custom(
        index: int,
        name: str,
        channel_type: ChannelType = ChannelType.UNKNOWN,
    ) -> Channel:

        return FakeMixer._create_channel(
            index=index,
            name=name,
            channel_type=channel_type,
        )

    # ==========================================================
    # Vocais
    # ==========================================================

    @staticmethod
    def vocal(
        index: int,
        name: str = "Mic Lead",
    ) -> Channel:

        channel = FakeMixer._create_channel(
            index=index,
            name=name,
            channel_type=ChannelType.VOCAL,
        )

        channel.hpf.enable(100.0)

        channel.eq.enable()

        channel.compressor.enable(
            threshold=-20.0,
            ratio=3.0,
            attack=10.0,
            release=120.0,
        )

        channel.gate.enable(
            threshold=-50.0,
            attack=5.0,
            hold=30.0,
            release=120.0,
        )

        return channel

    # ==========================================================
    # Púlpito
    # ==========================================================

    @staticmethod
    def pulpit(
        index: int,
        name: str = "Púlpito",
    ) -> Channel:

        channel = FakeMixer._create_channel(
            index=index,
            name=name,
            channel_type=ChannelType.PULPIT,
        )

        channel.hpf.enable(100.0)

        channel.eq.enable()

        channel.compressor.enable(
            threshold=-18.0,
            ratio=2.5,
            attack=10.0,
            release=120.0,
        )

        return channel

    # ==========================================================
    # Violão
    # ==========================================================

    @staticmethod
    def acoustic_guitar(
        index: int,
        name: str = "Violão",
    ) -> Channel:

        channel = FakeMixer._create_channel(
            index=index,
            name=name,
            channel_type=ChannelType.ACOUSTIC_GUITAR,
        )

        channel.hpf.enable(80.0)

        channel.eq.enable()

        channel.compressor.enable(
            threshold=-15.0,
            ratio=2.0,
            attack=10.0,
            release=100.0,
        )

        return channel

    # ==========================================================
    # Guitarra
    # ==========================================================

    @staticmethod
    def electric_guitar(
        index: int,
        name: str = "Guitarra",
    ) -> Channel:

        channel = FakeMixer._create_channel(
            index=index,
            name=name,
            channel_type=ChannelType.ELECTRIC_GUITAR,
        )

        channel.hpf.enable(80.0)

        channel.eq.enable()

        return channel

    # ==========================================================
    # Baixo
    # ==========================================================

    @staticmethod
    def bass(
        index: int,
        name: str = "Baixo",
    ) -> Channel:

        channel = FakeMixer._create_channel(
            index=index,
            name=name,
            channel_type=ChannelType.BASS,
        )

        channel.eq.enable()

        channel.compressor.enable(
            threshold=-20.0,
            ratio=4.0,
            attack=10.0,
            release=120.0,
        )

        return channel

    # ==========================================================
    # Teclado
    # ==========================================================

    @staticmethod
    def keyboard(
        index: int,
        name: str = "Teclado",
    ) -> Channel:

        channel = FakeMixer._create_channel(
            index=index,
            name=name,
            channel_type=ChannelType.KEYBOARD,
        )

        channel.hpf.enable(80.0)

        return channel

    # ==========================================================
    # Cajón
    # ==========================================================

    @staticmethod
    def cajon(
        index: int,
        name: str = "Cajón",
    ) -> Channel:

        channel = FakeMixer._create_channel(
            index=index,
            name=name,
            channel_type=ChannelType.CAJON,
        )

        channel.hpf.enable(60.0)

        channel.compressor.enable(
            threshold=-18.0,
            ratio=3.0,
            attack=8.0,
            release=100.0,
        )

        return channel

    # ==========================================================
    # Playback
    # ==========================================================

    @staticmethod
    def playback(
        index: int,
        name: str = "Playback",
    ) -> Channel:

        return FakeMixer._create_channel(
            index=index,
            name=name,
            channel_type=ChannelType.PLAYBACK,
        )

    # ==========================================================
    # Ambiente
    # ==========================================================

    @staticmethod
    def condenser(
        index: int,
        name: str = "Ambiente",
    ) -> Channel:

        channel = FakeMixer._create_channel(
            index=index,
            name=name,
            channel_type=ChannelType.AMBIENT,
        )

        channel.hpf.enable(100.0)
        channel.phantom.enabled = True

        return channel
    # ==========================================================
    # Cenários
    # ==========================================================

    @staticmethod
    def church_default() -> Mixer:
        """
        Configuração padrão utilizada pela maioria
        dos testes do Checklist.
        """

        mixer = FakeMixer.empty()

        mixer.channels.extend(
            [
                FakeMixer.vocal(
                    1,
                    "Mic Lead",
                ),
                FakeMixer.vocal(
                    2,
                    "Mic Back",
                ),
                FakeMixer.pulpit(3),
                FakeMixer.acoustic_guitar(4),
                FakeMixer.electric_guitar(5),
                FakeMixer.bass(6),
                FakeMixer.keyboard(7),
                FakeMixer.cajon(8),
                FakeMixer.playback(9),
                FakeMixer.condenser(10),
            ]
        )

        return mixer

    @staticmethod
    def rehearsal() -> Mixer:
        """
        Cenário de ensaio.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:
            channel.compressor.disable()

        return mixer

    @staticmethod
    def sunday_service() -> Mixer:
        """
        Cenário utilizado antes do culto.
        """

        return FakeMixer.clone(
            FakeMixer.church_default()
        )

    @staticmethod
    def unnamed_channels() -> Mixer:
        """
        Todos os canais sem nome.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:
            channel.name = ""

        return mixer

    @staticmethod
    def no_aux_sends() -> Mixer:
        """
        Remove todos os AUX Sends.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:
            channel.aux_sends.clear()

        return mixer

    @staticmethod
    def missing_hpf() -> Mixer:
        """
        Remove o HPF dos canais que o utilizam.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:

            if channel.hpf.enabled:
                channel.hpf.disable()

        return mixer

    @staticmethod
    def wrong_hpf_frequency() -> Mixer:
        """
        Configura frequência incorreta do HPF.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:

            if channel.hpf.enabled:
                channel.hpf.frequency = 50.0

        return mixer

    @staticmethod
    def missing_lpf() -> Mixer:
        """
        Remove todos os LPFs.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:
            channel.lpf.disable()

        return mixer

    @staticmethod
    def missing_compressor() -> Mixer:
        """
        Remove todos os compressores.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:
            channel.compressor.disable()

        return mixer

    @staticmethod
    def unnecessary_gate() -> Mixer:
        """
        Habilita Gate em todos os canais.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:

            channel.gate.enable(
                threshold=-40.0,
                attack=5.0,
                hold=50.0,
                release=100.0,
            )

        return mixer

    @staticmethod
    def wrong_phantom() -> Mixer:
        """
        Ativa Phantom em todos os canais.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:
            channel.phantom.enabled = True

        return mixer

    @staticmethod
    def stress_test() -> Mixer:
        """
        Cria uma mesa de 64 canais.
        """

        mixer = FakeMixer.empty()

        for index in range(1, 65):

            mixer.channels.append(
                FakeMixer.custom(
                    index=index,
                    name=f"Canal {index:02d}",
                )
            )

        return mixer



