"""
Audio Copilot 
Knowledge Base

Base de conhecimento utilizada pelo
Assistente Técnico.
"""

from __future__ import annotations

from assistant.answer import Answer
from assistant.intent import Intent


class KnowledgeBase:
    """
    Base de conhecimento do Assistente Técnico.

    Nesta Sprint (I-085) as respostas são
    estáticas e baseadas em regras simples.

    Nas próximas Sprints esta classe será
    integrada ao Recommendation Engine,
    Recommendation Profiles e à Base de
    Conhecimento completa do projeto.
    """

    def answer(
        self,
        intent: Intent,
    ) -> Answer:
        """
        Retorna uma resposta para a intenção
        identificada.
        """

        if intent.name == "hpf":
            return Answer(
                text=(
                    "O High Pass Filter (HPF) remove "
                    "frequências graves indesejadas, "
                    "reduzindo ruídos de palco, vibrações "
                    "e efeito de proximidade."
                )
            )

        if intent.name == "lpf":
            return Answer(
                text=(
                    "O Low Pass Filter (LPF) remove "
                    "frequências muito altas quando "
                    "necessário para controlar excesso "
                    "de brilho ou ruído."
                )
            )

        if intent.name == "eq":
            return Answer(
                text=(
                    "O Equalizador permite ajustar a "
                    "resposta em frequência do canal "
                    "para melhorar clareza, presença "
                    "e equilíbrio tonal."
                )
            )

        if intent.name == "compressor":
            return Answer(
                text=(
                    "O Compressor reduz a diferença entre "
                    "sons fortes e fracos, proporcionando "
                    "maior consistência no volume."
                )
            )

        if intent.name == "gate":
            return Answer(
                text=(
                    "O Gate fecha automaticamente o canal "
                    "quando o sinal fica abaixo do limite "
                    "configurado, reduzindo vazamentos e "
                    "ruídos."
                )
            )

        if intent.name == "phantom":
            return Answer(
                text=(
                    "O Phantom Power fornece alimentação "
                    "de 48 V para microfones condensadores "
                    "e alguns equipamentos ativos."
                )
            )

        if intent.name == "polarity":
            return Answer(
                text=(
                    "A inversão de polaridade pode corrigir "
                    "cancelamentos de fase entre sinais que "
                    "captam a mesma fonte sonora."
                )
            )

        if intent.name == "low_frequency":
            return Answer(
                text=(
                    "Excesso de graves normalmente pode ser "
                    "corrigido utilizando o HPF ou reduzindo "
                    "a região entre aproximadamente "
                    "200 Hz e 300 Hz."
                )
            )

        if intent.name == "mid_frequency":
            return Answer(
                text=(
                    "Os médios influenciam diretamente a "
                    "clareza e inteligibilidade da voz e "
                    "dos instrumentos."
                )
            )

        if intent.name == "high_frequency":
            return Answer(
                text=(
                    "Os agudos adicionam brilho e definição, "
                    "mas em excesso podem tornar o som "
                    "áspero ou fatigante."
                )
            )

        return Answer(
            text=(
                "Ainda não possuo conhecimento suficiente "
                "para responder essa pergunta. "
                "Novos conteúdos serão adicionados nas "
                "próximas versões do Audio Copilot."
            ),
            confidence=0.0,
        )


