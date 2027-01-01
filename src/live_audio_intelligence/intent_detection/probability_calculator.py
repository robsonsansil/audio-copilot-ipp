"""
Audio Copilot

I-105.3 — Intent Detection
Component: Probability Calculator

Responsável por calcular a probabilidade de uma intenção
a partir de um conjunto de evidências.

Este componente não toma decisões.

Sua única responsabilidade é atribuir um nível de confiança
a uma possível Intent.

Utiliza exclusivamente os modelos oficiais do I-105.1.
"""

from __future__ import annotations

from live_audio_intelligence.models.evidence import Evidence


class ProbabilityCalculator:
    """
    Calcula a probabilidade de uma Intent com base
    nas evidências correlacionadas.
    """

    def calculate(
        self,
        evidences: list[Evidence],
    ) -> float:
        """
        Calcula a probabilidade média considerando
        a confiança das evidências.

        Retorna um valor entre 0.0 e 1.0.
        """

        if not evidences:
            return 0.0

        confidence = sum(
            evidence.confidence
            for evidence in evidences
        )

        probability = confidence / len(evidences)

        return max(0.0, min(1.0, probability))

    def __repr__(self) -> str:
        return "ProbabilityCalculator()"

