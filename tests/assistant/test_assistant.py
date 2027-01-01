"""
Audio Copilot 

Testes do Technical Assistant.
"""

from assistant.assistant import TechnicalAssistant


def test_hpf_question():
    """
    Deve responder perguntas sobre HPF.
    """

    assistant = TechnicalAssistant()

    answer = assistant.ask(
        "O que é HPF?"
    )

    assert answer.has_content


def test_eq_question():
    """
    Deve responder perguntas sobre Equalizador.
    """

    assistant = TechnicalAssistant()

    answer = assistant.ask(
        "Para que serve o equalizador?"
    )

    assert answer.has_content


def test_unknown_question():
    """
    Perguntas desconhecidas devem gerar
    uma resposta padrão.
    """

    assistant = TechnicalAssistant()

    answer = assistant.ask(
        "Qual é a velocidade da luz?"
    )

    assert answer.has_content
    assert answer.confidence == 0.0


def test_empty_question():
    """
    Perguntas vazias devem gerar
    uma resposta padrão.
    """

    assistant = TechnicalAssistant()

    answer = assistant.ask(
        ""
    )

    assert answer.has_content
    assert answer.confidence == 0.0


def test_assistant_returns_answer():
    """
    O Assistente sempre deve retornar
    um objeto Answer.
    """

    assistant = TechnicalAssistant()

    answer = assistant.ask(
        "Compressor"
    )

    assert answer is not None


def test_many_questions():
    """
    O Assistente deve responder várias
    perguntas consecutivas.
    """

    assistant = TechnicalAssistant()

    questions = [
        "HPF",
        "LPF",
        "Equalizador",
        "Compressor",
        "Gate",
        "Phantom",
        "Polaridade",
    ]

    for question in questions:

        answer = assistant.ask(question)

        assert answer.has_content



