"""
Audio Copilot 

Testes do Question Parser.
"""

from assistant.parser import QuestionParser


def test_parse_hpf():
    """
    Deve identificar perguntas sobre HPF.
    """

    parser = QuestionParser()

    intent = parser.parse(
        "O que é HPF?"
    )

    assert intent.name == "hpf"


def test_parse_lpf():
    """
    Deve identificar perguntas sobre LPF.
    """

    parser = QuestionParser()

    intent = parser.parse(
        "O que é LPF?"
    )

    assert intent.name == "lpf"


def test_parse_eq():
    """
    Deve identificar perguntas sobre Equalizador.
    """

    parser = QuestionParser()

    intent = parser.parse(
        "Como funciona o equalizador?"
    )

    assert intent.name == "eq"


def test_parse_compressor():
    """
    Deve identificar perguntas sobre Compressor.
    """

    parser = QuestionParser()

    intent = parser.parse(
        "Para que serve o compressor?"
    )

    assert intent.name == "compressor"


def test_parse_gate():
    """
    Deve identificar perguntas sobre Gate.
    """

    parser = QuestionParser()

    intent = parser.parse(
        "Quando devo usar Gate?"
    )

    assert intent.name == "gate"


def test_parse_phantom():
    """
    Deve identificar perguntas sobre Phantom Power.
    """

    parser = QuestionParser()

    intent = parser.parse(
        "O que é Phantom Power?"
    )

    assert intent.name == "phantom"


def test_parse_polarity():
    """
    Deve identificar perguntas sobre Polaridade.
    """

    parser = QuestionParser()

    intent = parser.parse(
        "Quando inverter a polaridade?"
    )

    assert intent.name == "polarity"


def test_parse_unknown():
    """
    Perguntas desconhecidas devem
    retornar intenção desconhecida.
    """

    parser = QuestionParser()

    intent = parser.parse(
        "Qual a previsão do tempo?"
    )

    assert intent.is_unknown
    assert intent.confidence == 0.0



