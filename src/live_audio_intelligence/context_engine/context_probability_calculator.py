"""
Audio Copilot

I-105.4 — Context Engine
Component: Context Probability Calculator

Responsável por calcular a probabilidade de um contexto
a partir de um conjunto de intenções correlacionadas.

Este componente não identifica contextos.

Este componente não produz objetos Context.

Sua única responsabilidade é calcular uma probabilidade
utilizando exclusivamente as intenções recebidas.
"""

from __future__ import annotations

from dataclasses import dataclass

from live_audio_intelligence.models.intent import Intent


@dataclass(slots=True)
class ContextProbabilityCalculator:
    """
    Calcula a probabilidade de um contexto.

    Nesta primeira implementação, a probabilidade é
    calculada pela média da confiança das intenções
    correlacionadas.

    A estratégia poderá evoluir futuramente sem alterar
    sua interface pública.
    """

    def calculate(
        self,
        intents: list[Intent],
    ) -> float:
        """
        Calcula a probabilidade do contexto.

        Parameters
        ----------
        intents:
            Lista de intenções correlacionadas.

        Returns
        -------
        float
            Probabilidade entre 0.0 e 1.0.
        """

        if not intents:
            return 0.0

        probability = (
            sum(intent.confidence for intent in intents)
            / len(intents)
        )

        return max(0.0, min(1.0, probability))

    def __repr__(self) -> str:
        return "ContextProbabilityCalculator()"

