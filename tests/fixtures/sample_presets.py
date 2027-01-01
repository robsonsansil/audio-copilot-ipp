"""
Audio Copilot 

Sample Presets

Presets de exemplo utilizados pelos testes de integração.
"""

from __future__ import annotations

from audio.mixer import Mixer

from tests.fixtures.fake_mixer import FakeMixer


class SamplePresets:
    """
    Biblioteca de presets utilizados pelos testes.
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
        Preset típico de ensaio.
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
        Preset utilizado antes do culto.
        """

        return FakeMixer.clone(
            FakeMixer.church_default()
        )

    @staticmethod
    def vocal_only() -> Mixer:
        """
        Apenas canais de voz.
        """

        mixer = FakeMixer.empty()

        mixer.channels.extend(
            [
                FakeMixer.vocal(1, "Mizael"),
                FakeMixer.vocal(2, "Patrícia"),
                FakeMixer.pulpit(3),
            ]
        )

        return mixer

    @staticmethod
    def worship_band() -> Mixer:
        """
        Banda completa de louvor.
        """

        mixer = FakeMixer.empty()

        mixer.channels.extend(
            [
                FakeMixer.vocal(1, "Mizael"),
                FakeMixer.vocal(2, "Patrícia"),
                FakeMixer.pulpit(3),
                FakeMixer.acoustic_guitar(4),
                FakeMixer.electric_guitar(5),
                FakeMixer.bass(6),
                FakeMixer.keyboard(7),
                FakeMixer.cajon(8),
            ]
        )

        return mixer

    @staticmethod
    def playback() -> Mixer:
        """
        Banda com playback.
        """

        mixer = SamplePresets.worship_band()

        mixer.channels.append(
            FakeMixer.playback(9)
        )

        return mixer

    @staticmethod
    def full() -> Mixer:
        """
        Preset completo utilizado pelos testes.
        """

        mixer = SamplePresets.playback()

        mixer.channels.append(
            FakeMixer.condenser(
                10,
                "Ambiente",
            )
        )

        return mixer



