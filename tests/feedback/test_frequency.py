"""
Audio Copilot 

Testes da classe Frequency.
"""

from feedback.frequency import Frequency


def test_hertz_value():
    """
    Deve armazenar a frequência em Hertz.
    """

    frequency = Frequency(250)

    assert frequency.hertz == 250


def test_label_in_hertz():
    """
    Frequências abaixo de 1000 Hz devem ser
    exibidas em Hertz.
    """

    frequency = Frequency(315)

    assert frequency.label == "315 Hz"


def test_label_in_kilohertz():
    """
    Frequências iguais ou superiores a 1000 Hz
    devem ser exibidas em kHz.
    """

    frequency = Frequency(2500)

    assert frequency.label == "2.5 kHz"


def test_string_representation_hertz():
    """
    A representação textual deve utilizar Hertz.
    """

    frequency = Frequency(630)

    assert str(frequency) == "630 Hz"


def test_string_representation_kilohertz():
    """
    A representação textual deve utilizar kHz.
    """

    frequency = Frequency(6300)

    assert str(frequency) == "6.3 kHz"


def test_one_kilohertz():
    """
    Deve formatar corretamente 1000 Hz.
    """

    frequency = Frequency(1000)

    assert frequency.label == "1.0 kHz"


def test_decimal_frequency():
    """
    Deve aceitar frequências decimais.
    """

    frequency = Frequency(315.5)

    assert frequency.hertz == 315.5


def test_zero_frequency():
    """
    Deve aceitar frequência zero.
    """

    frequency = Frequency(0)

    assert frequency.label == "0 Hz"



