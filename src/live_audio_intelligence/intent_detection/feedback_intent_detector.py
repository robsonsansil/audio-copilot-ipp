"""
Audio Copilot

I-105.3 — Intent Detection
Component: Feedback Intent Detector

Responsável por identificar possíveis intenções relacionadas
à ocorrência de feedback acústico a partir de um conjunto de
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


class FeedbackIntentDetector:
    """
    Detecta intenções relacionadas à possibilidade de
    ocorrência de feedback acústico.

    Nesta primeira implementação, qualquer conjunto não vazio
    de evidências gera uma Intent do tipo
    'feedback_risk'.

    Futuras versões poderão correlacionar energia em bandas
    específicas, ganho elevado, proximidade do microfone,
    posição de monitores e outras informações, sem alterar
    a interface pública deste componente.
    """

    INTENT_TYPE = "feedback_risk"

    def detect(
        self,
        evidences: list[Evidence],
        probability: float,
    ) -> Intent | None:
        """
        Produz uma Intent a partir de evidências
        correlacionadas.

        Parameters
        ----------
        evidences:
            Lista de objetos Evidence correlacionados.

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
            "FeedbackIntentDetector("
            f"intent_type={self.INTENT_TYPE!r})"
        )

