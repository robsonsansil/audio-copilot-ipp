"""
Audio Copilot

I-105.3 — Intent Detection
Component: Vocal Intent Detector

Responsável por identificar possíveis intenções relacionadas
à utilização de voz humana a partir de um conjunto de
evidências produzidas pelo Audio Analysis.

Este componente não controla equipamentos.

Este componente não executa assistências.

Este componente não toma decisões.

Sua única responsabilidade é transformar um conjunto de
Evidence correlacionadas em um objeto Intent.

Utiliza exclusivamente os modelos oficiais do I-105.1.
"""

from __future__ import annotations

from live_audio_intelligence.models.evidence import Evidence
from live_audio_intelligence.models.intent import Intent


class VocalIntentDetector:
    """
    Detecta intenções relacionadas ao uso de voz.

    Nesta primeira implementação, toda coleção não vazia de
    evidências gera uma Intent do tipo 'vocal_activity'.

    Futuras versões poderão utilizar regras mais sofisticadas
    envolvendo correlação temporal, frequência, intensidade
    e contexto, sem alterar a interface pública.
    """

    INTENT_TYPE = "vocal_activity"

    def detect(
        self,
        evidences: list[Evidence],
        probability: float,
    ) -> Intent | None:
        """
        Produz uma Intent a partir de evidências correlacionadas.

        Parameters
        ----------
        evidences:
            Evidências relacionadas.

        probability:
            Probabilidade previamente calculada pelo
            ProbabilityCalculator.

        Returns
        -------
        Intent | None
            Intent produzida ou None caso não existam
            evidências.
        """

        if not evidences:
            return None

        first = evidences[0]

        return Intent(
            intent_type=self.INTENT_TYPE,
            channel=first.channel,
            confidence=probability,
            timestamp=first.timestamp,
            metadata={
                "source": self.__class__.__name__,
                "evidence_count": len(evidences),
            },
        )

    def __repr__(self) -> str:
        return (
            "VocalIntentDetector("
            f"intent_type={self.INTENT_TYPE!r})"
        )

