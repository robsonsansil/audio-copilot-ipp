"""
Audio Copilot

I-105.5 — Live Audio Intelligence
Module: Assistance Probability Calculator

Responsável por calcular o nível de confiança de uma
assistência inteligente a partir do contexto operacional.

Este módulo não executa assistências.

Este módulo não consulta a console.

Este módulo apenas transforma um Context em um
ConfidenceScore.
"""

from __future__ import annotations

from live_audio_intelligence.models.confidence_score import ConfidenceScore
from live_audio_intelligence.models.context import Context


class AssistanceProbabilityCalculator:
    """
    Calcula o nível de confiança de uma assistência.

    Nenhuma decisão é tomada nesta classe.

    Sua única responsabilidade é produzir um
    ConfidenceScore a partir do Context recebido.
    """

    def calculate(
        self,
        context: Context,
    ) -> ConfidenceScore:
        """
        Calcula o nível de confiança da assistência.

        Parameters
        ----------
        context:
            Contexto operacional produzido pelo
            Context Engine.

        Returns
        -------
        ConfidenceScore
            Nível de confiança calculado.
        """

        return ConfidenceScore(
            score=context.confidence,
            evidences={
                "context": context.confidence,
            },
            metadata={
                "context": context.context_type,
            },
        )

    def __repr__(self) -> str:
        return "AssistanceProbabilityCalculator()"

