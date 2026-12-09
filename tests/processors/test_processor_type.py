"""
Audio Copilot IPP

Testes do
ProcessorType.
"""

from processors.processor_type import (
    ProcessorType,
)


def test_equalizer() -> None:
    """
    Deve possuir o tipo
    Equalizer.
    """

    assert (
        ProcessorType.EQUALIZER.value
        == "Equalizer"
    )


def test_compressor() -> None:
    """
    Deve possuir o tipo
    Compressor.
    """

    assert (
        ProcessorType.COMPRESSOR.value
        == "Compressor"
    )


def test_gate() -> None:
    """
    Deve possuir o tipo
    Gate.
    """

    assert (
        ProcessorType.GATE.value
        == "Gate"
    )


def test_de_esser() -> None:
    """
    Deve possuir o tipo
    De-Esser.
    """

    assert (
        ProcessorType.DE_ESSER.value
        == "De-Esser"
    )


def test_fx() -> None:
    """
    Deve possuir o tipo
    FX.
    """

    assert (
        ProcessorType.FX.value
        == "FX"
    )


def test_reverb() -> None:
    """
    Deve possuir o tipo
    Reverb.
    """

    assert (
        ProcessorType.REVERB.value
        == "Reverb"
    )


def test_delay() -> None:
    """
    Deve possuir o tipo
    Delay.
    """

    assert (
        ProcessorType.DELAY.value
        == "Delay"
    )


def test_chorus() -> None:
    """
    Deve possuir o tipo
    Chorus.
    """

    assert (
        ProcessorType.CHORUS.value
        == "Chorus"
    )


def test_fx_send() -> None:
    """
    Deve possuir o tipo
    FX Send.
    """

    assert (
        ProcessorType.FX_SEND.value
        == "FX Send"
    )


def test_fx_return() -> None:
    """
    Deve possuir o tipo
    FX Return.
    """

    assert (
        ProcessorType.FX_RETURN.value
        == "FX Return"
    )


def test_total_types() -> None:
    """
    Deve possuir dez
    tipos cadastrados.
    """

    assert (
        len(
            ProcessorType
        )
        == 10
    )