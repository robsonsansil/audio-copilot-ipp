"""
Audio Copilot 

Scenario Factory

Cenários utilizados pelos testes do Checklist
e do Motor de Recomendações.
"""

from __future__ import annotations

from audio.mixer import Mixer

from tests.fixtures.fake_mixer import FakeMixer


class ScenarioFactory:
    """
    Factory responsável por criar cenários utilizados
    pelos testes unitários e de integração.
    """

    @staticmethod
    def empty() -> Mixer:
        """
        Mesa vazia.
        """
        return FakeMixer.empty()

    @staticmethod
    def church_default() -> Mixer:
        """
        Configuração padrão da igreja.
        """
        return FakeMixer.church_default()

    @staticmethod
    def rehearsal() -> Mixer:
        """
        Cenário típico de ensaio.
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
        Cenário utilizado imediatamente antes do culto.
        """

        return FakeMixer.clone(
            FakeMixer.church_default()
        )

    @staticmethod
    def missing_hpf() -> Mixer:
        """
        Remove o HPF dos canais que deveriam utilizá-lo.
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
        Altera a frequência do HPF.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:

            if channel.hpf.enabled:
                channel.hpf.frequency = 50.0

        return mixer

    @staticmethod
    def wrong_eq() -> Mixer:
        """
        Desabilita o Equalizador dos canais.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:
            channel.eq.disable()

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
    def missing_gate() -> Mixer:
        """
        Remove o Gate dos canais que deveriam utilizá-lo.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:

            if channel.gate.enabled:
                channel.gate.disable()

        return mixer

    @staticmethod
    def unnecessary_gate() -> Mixer:
        """
        Ativa Gate em todos os canais.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:

            channel.gate.enable(
                threshold=-40,
                attack=5,
                hold=50,
                release=100,
            )

        return mixer

    @staticmethod
    def wrong_phantom() -> Mixer:
        """
        Ativa Phantom Power em todos os canais.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:
            channel.phantom.enable()

        return mixer

    @staticmethod
    def wrong_polarity() -> Mixer:
        """
        Inverte a polaridade de todos os canais.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:
            channel.polarity_inverted = (
                not channel.polarity_inverted
            )

        return mixer

    @staticmethod
    def no_aux_sends() -> Mixer:
        """
        Remove todos os envios AUX.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:
            channel.aux_sends.clear()

        return mixer

    @staticmethod
    def unnamed_channels() -> Mixer:
        """
        Remove o nome de todos os canais.
        """

        mixer = FakeMixer.clone(
            FakeMixer.church_default()
        )

        for channel in mixer.channels:
            channel.name = ""

        return mixer

    @staticmethod
    def stress_test() -> Mixer:
        """
        Cria uma mesa com 64 canais.
        """

        mixer = FakeMixer.empty()

        for index in range(1, 65):

            mixer.add_channel(
                FakeMixer.custom(
                    index=index,
                    name=f"Canal {index}",
                )
            )

        return mixer



