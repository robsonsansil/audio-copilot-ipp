"""
Audio Copilot 

Teste do Checklist Inteligente.

Este teste cria uma mesa simulada e executa todas
as regras do Checklist, sem necessidade de conexão
com uma Soundcraft Ui24R.
"""

from audio.mixer import Mixer
from audio.channel import Channel
from audio.hpf import HPF
from audio.lpf import LPF
from audio.gate import Gate
from audio.compressor import Compressor
from audio.eq import EQ
from audio.phantom import Phantom

from checklist.engine import ChecklistEngine
from checklist.report_formatter import ReportFormatter


def create_channel(
    index: int,
    name: str,
    hpf_enabled: bool,
    phantom_enabled: bool,
) -> Channel:
    """
    Cria um canal de teste.
    """

    channel = Channel()

    channel.index = index
    channel.name = name

    channel.hpf = HPF(
        enabled=hpf_enabled,
        frequency=100.0,
    )

    channel.lpf = LPF(
        enabled=False,
        frequency=20000.0,
    )

    channel.phantom = Phantom(
        enabled=phantom_enabled,
    )

    channel.gate = Gate(
        enabled=False,
    )

    channel.compressor = Compressor(
        enabled=True,
    )

    channel.eq = EQ()

    channel.aux_sends = []

    return channel


def create_mixer() -> Mixer:
    """
    Cria uma mesa simulada.
    """

    mixer = Mixer()

    mixer.channels = [

        create_channel(
            1,
            "Pulpito",
            True,
            False,
        ),

        create_channel(
            2,
            "Vocal Mizael",
            True,
            False,
        ),

        create_channel(
            3,
            "Vocal Patricia",
            True,
            False,
        ),

        create_channel(
            4,
            "Violao",
            True,
            False,
        ),

        create_channel(
            5,
            "Guitarra",
            True,
            False,
        ),

        create_channel(
            6,
            "Baixo",
            False,
            False,
        ),

        create_channel(
            7,
            "Cajon",
            False,
            False,
        ),

        create_channel(
            8,
            "Microfone Condensador",
            True,
            False,      # <- propositalmente errado
        ),

    ]

    return mixer


def main():

    print()
    print("=" * 70)
    print("Audio Copilot ")
    print("CHECKLIST INTELIGENTE")
    print("=" * 70)

    mixer = create_mixer()

    engine = ChecklistEngine()

    result = engine.execute(mixer)

    report = ReportFormatter.format(result)

    print(report)


if __name__ == "__main__":
    main()



