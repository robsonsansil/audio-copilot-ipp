"""
Audio Copilot 
Technical Assistant

Primeira interface conversacional do Audio Copilot.
"""

from __future__ import annotations

from assistant.answer import Answer
from assistant.parser import QuestionParser
from assistant.knowledge import KnowledgeBase


class TechnicalAssistant:
    """
    Assistente responsável por responder dúvidas
    técnicas sobre operação da mesa de som.

    Nesta Sprint (I-085) o Assistente utiliza
    apenas a Base de Conhecimento local.
    """

    def __init__(self) -> None:
        """
        Inicializa o Assistente Técnico.
        """

        self._parser = QuestionParser()
        self._knowledge = KnowledgeBase()

    def ask(
        self,
        question: str,
    ) -> Answer:
        """
        Processa uma pergunta e retorna
        uma resposta técnica.
        """

        intent = self._parser.parse(question)

        return self._knowledge.answer(intent)


