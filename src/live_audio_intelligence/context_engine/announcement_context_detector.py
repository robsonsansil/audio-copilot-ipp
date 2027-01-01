"""
Audio Copilot

I-105.4 — Context Engine
Component: Announcement Context Detector

Responsável por identificar o contexto de avisos a partir
de um conjunto de intenções correlacionadas.

Este componente não toma decisões.

Este componente não controla equipamentos.

Sua única responsabilidade é produzir um objeto Context
quando houver evidências suficientes para caracterizar
o contexto de avisos.
"""

from __future__ import annotations

from dataclasses import dataclass

from live_audio_intelligence.models.context import Context
from live_audio_intelligence.models.intent import Intent


@dataclass(slots=True)
class AnnouncementContextDetector:
    """
    Detector do contexto de avisos.

    Nesta primeira implementação, qualquer conjunto não vazio
    de intenções pode produzir um Context.

    Regras mais sofisticadas poderão ser adicionadas
    futuramente sem alterar a interface pública.
    """

    CONTEXT_TYPE = "announcement"

    def detect(
        self,
        intents: list[Intent],
        probability: float,
    ) -> Context | None:
        """
        Produz um Context a partir de intenções correlacionadas.

        Parameters
        ----------
        intents:
            Intenções relacionadas.

        probability:
            Probabilidade previamente calculada pelo
            ContextProbabilityCalculator.

        Returns
        -------
        Context | None
            Context produzido ou None caso não existam
            intenções.
        """

        if not intents:
            return None

        return Context(
            context_type=self.CONTEXT_TYPE,
            confidence=probability,
            timestamp=intents[0].timestamp,
            metadata={
                "source": self.__class__.__name__,
                "intent_count": len(intents),
            },
        )

    def __repr__(self) -> str:
        return (
            "AnnouncementContextDetector("
            f"context_type='{self.CONTEXT_TYPE}')"
        )

