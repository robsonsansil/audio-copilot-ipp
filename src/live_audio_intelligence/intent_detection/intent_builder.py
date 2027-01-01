"""
Audio Copilot

I-105.3 — Intent Detection
Component: Intent Builder

Responsável por construir objetos Intent utilizando
exclusivamente os modelos oficiais definidos no I-105.1.

Este componente centraliza a criação de objetos Intent,
garantindo consistência entre todos os detectores do
Intent Detection.

Este componente não interpreta evidências.

Este componente não calcula probabilidades.

Este componente não toma decisões.

Sua única responsabilidade é instanciar objetos Intent.

Utiliza exclusivamente os modelos oficiais do I-105.1.
"""

from __future__ import annotations

from live_audio_intelligence.models.evidence import Evidence
from live_audio_intelligence.models.intent import Intent


class IntentBuilder:
    """
    Constrói objetos Intent.

    Todos os detectores do Intent Detection deverão utilizar
    este componente para criar objetos Intent, evitando
    duplicação de código e mantendo um único ponto oficial
    de construção.
    """

    def build(
        self,
        *,
        intent_type: str,
        evidences: list[Evidence],
        confidence: float,
        source: str,
    ) -> Intent:
        """
        Constrói um objeto Intent.

        Parameters
        ----------
        intent_type:
            Tipo da intenção.

        evidences:
            Evidências utilizadas na identificação.

        confidence:
            Probabilidade calculada para a intenção.

        source:
            Nome do detector responsável.

        Returns
        -------
        Intent
            Objeto Intent oficial do I-105.1.
        """

        if not evidences:
            raise ValueError(
                "At least one Evidence is required "
                "to build an Intent."
            )

        first = evidences[0]

        return Intent(
            intent_type=intent_type,
            channel=first.channel,
            confidence=confidence,
            timestamp=first.timestamp,
            metadata={
                "source": source,
                "evidence_count": len(evidences),
            },
        )

    def __repr__(self) -> str:
        return "IntentBuilder()"

