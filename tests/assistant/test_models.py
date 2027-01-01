"""
Audio Copilot 

Testes dos modelos do Assistente Técnico.
"""

from assistant.answer import Answer
from assistant.intent import Intent
from assistant.question import Question


def test_question_normalized():
    """
    Deve normalizar a pergunta.
    """

    question = Question(
        "   O que é HPF?   "
    )

    assert (
        question.normalized
        == "o que é hpf?"
    )


def test_question_empty():
    """
    Deve identificar perguntas vazias.
    """

    question = Question("")

    assert question.is_empty


def test_question_not_empty():
    """
    Deve identificar perguntas válidas.
    """

    question = Question(
        "Compressor"
    )

    assert not question.is_empty


def test_answer_has_content():
    """
    Deve identificar respostas com conteúdo.
    """

    answer = Answer(
        text="Resposta."
    )

    assert answer.has_content
    assert not answer.is_empty


def test_answer_empty():
    """
    Deve identificar respostas vazias.
    """

    answer = Answer(
        text=""
    )

    assert answer.is_empty
    assert not answer.has_content


def test_answer_default_values():
    """
    Deve utilizar os valores padrão.
    """

    answer = Answer(
        text="Teste"
    )

    assert answer.confidence == 1.0
    assert answer.source == "Base de Conhecimento"


def test_unknown_intent():
    """
    Deve criar uma intenção desconhecida.
    """

    intent = Intent.unknown()

    assert intent.is_unknown
    assert not intent.is_known
    assert intent.name == "unknown"
    assert intent.confidence == 0.0


def test_known_intent():
    """
    Deve identificar uma intenção conhecida.
    """

    intent = Intent(
        name="hpf"
    )

    assert intent.is_known
    assert not intent.is_unknown
    assert intent.name == "hpf"
    assert intent.confidence == 1.0



