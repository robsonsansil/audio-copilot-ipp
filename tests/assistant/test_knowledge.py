"""
Audio Copilot 

Testes da Knowledge Base.
"""

from assistant.intent import Intent
from assistant.knowledge import KnowledgeBase


def test_hpf_answer():
    """
    Deve retornar uma resposta sobre HPF.
    """

    knowledge = KnowledgeBase()

    answer = knowledge.answer(
        Intent("hpf")
    )

    assert answer.has_content
    assert answer.confidence == 1.0


def test_eq_answer():
    """
    Deve retornar uma resposta sobre Equalizador.
    """

    knowledge = KnowledgeBase()

    answer = knowledge.answer(
        Intent("eq")
    )

    assert answer.has_content
    assert answer.confidence == 1.0


def test_gate_answer():
    """
    Deve retornar uma resposta sobre Gate.
    """

    knowledge = KnowledgeBase()

    answer = knowledge.answer(
        Intent("gate")
    )

    assert answer.has_content
    assert answer.confidence == 1.0


def test_compressor_answer():
    """
    Deve retornar uma resposta sobre Compressor.
    """

    knowledge = KnowledgeBase()

    answer = knowledge.answer(
        Intent("compressor")
    )

    assert answer.has_content
    assert answer.confidence == 1.0


def test_phantom_answer():
    """
    Deve retornar uma resposta sobre Phantom Power.
    """

    knowledge = KnowledgeBase()

    answer = knowledge.answer(
        Intent("phantom")
    )

    assert answer.has_content
    assert answer.confidence == 1.0


def test_polarity_answer():
    """
    Deve retornar uma resposta sobre Polaridade.
    """

    knowledge = KnowledgeBase()

    answer = knowledge.answer(
        Intent("polarity")
    )

    assert answer.has_content
    assert answer.confidence == 1.0


def test_unknown_answer():
    """
    Uma intenção desconhecida deve retornar
    a resposta padrão.
    """

    knowledge = KnowledgeBase()

    answer = knowledge.answer(
        Intent.unknown()
    )

    assert answer.has_content
    assert answer.confidence == 0.0



