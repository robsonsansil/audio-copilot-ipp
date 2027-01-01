"""
Audio Copilot 
Question Parser

Responsável por identificar a intenção da pergunta
realizada ao Assistente Técnico.
"""

from __future__ import annotations

from assistant.intent import Intent


class QuestionParser:
    """
    Analisa perguntas em linguagem natural e
    identifica a intenção do usuário.

    Nesta Sprint (I-085), a identificação é
    baseada em palavras-chave.
    """

    def parse(
        self,
        question: str,
    ) -> Intent:
        """
        Analisa uma pergunta e retorna
        a intenção identificada.
        """

        text = question.lower().strip()

        if "hpf" in text:
            return Intent("hpf")

        if "lpf" in text:
            return Intent("lpf")

        if "eq" in text or "equalizador" in text:
            return Intent("eq")

        if "compressor" in text:
            return Intent("compressor")

        if "gate" in text:
            return Intent("gate")

        if "phantom" in text:
            return Intent("phantom")

        if "polaridade" in text:
            return Intent("polarity")

        if "grave" in text:
            return Intent("low_frequency")

        if "médio" in text or "medio" in text:
            return Intent("mid_frequency")

        if "agudo" in text:
            return Intent("high_frequency")

        return Intent.unknown()


