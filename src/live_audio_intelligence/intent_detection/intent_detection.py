"""
Audio Copilot

I-105.3 — Intent Detection

Pipeline principal responsável por transformar objetos
Evidence em objetos Intent.

Este componente orquestra todo o processo de Intent Detection.

Responsabilidades:

- receber Evidence;
- eliminar falsos positivos;
- correlacionar evidências;
- calcular probabilidade;
- executar detectores especializados;
- produzir objetos Intent.

Este componente não controla equipamentos.

Este componente não executa assistências.

Este componente não toma decisões.

Utiliza exclusivamente os modelos oficiais do I-105.1.
"""

from __future__ import annotations

from live_audio_intelligence.intent_detection.evidence_correlator import (
    EvidenceCorrelator,
)
from live_audio_intelligence.intent_detection.false_positive_filter import (
    FalsePositiveFilter,
)
from live_audio_intelligence.intent_detection.feedback_intent_detector import (
    FeedbackIntentDetector,
)
from live_audio_intelligence.intent_detection.instrument_intent_detector import (
    InstrumentIntentDetector,
)
from live_audio_intelligence.intent_detection.microphone_intent_detector import (
    MicrophoneIntentDetector,
)
from live_audio_intelligence.intent_detection.operator_intent_detector import (
    OperatorIntentDetector,
)
from live_audio_intelligence.intent_detection.probability_calculator import (
    ProbabilityCalculator,
)
from live_audio_intelligence.intent_detection.speech_intent_detector import (
    SpeechIntentDetector,
)
from live_audio_intelligence.intent_detection.vocal_intent_detector import (
    VocalIntentDetector,
)
from live_audio_intelligence.models.evidence import Evidence
from live_audio_intelligence.models.intent import Intent


class IntentDetection:
    """
    Pipeline principal do Intent Detection.

    A implementação desta primeira versão é propositalmente
    simples e totalmente determinística.

    Sua responsabilidade é apenas orquestrar os componentes
    especializados definidos no I-105.3.
    """

    def __init__(self) -> None:
        self._filter = FalsePositiveFilter()
        self._correlator = EvidenceCorrelator()
        self._probability = ProbabilityCalculator()

        self._detectors = [
            VocalIntentDetector(),
            InstrumentIntentDetector(),
            SpeechIntentDetector(),
            MicrophoneIntentDetector(),
            FeedbackIntentDetector(),
            OperatorIntentDetector(),
        ]

    def detect(
        self,
        evidences: list[Evidence],
    ) -> list[Intent]:
        """
        Executa o pipeline completo de Intent Detection.
        """

        if not evidences:
            return []

        evidences = self._filter.filter(evidences)

        if not evidences:
            return []

        groups = self._correlator.correlate(evidences)

        intents: list[Intent] = []

        for group in groups.values():

            probability = self._probability.calculate(group)

            for detector in self._detectors:

                intent = detector.detect(
                    evidences=group,
                    probability=probability,
                )

                if intent is not None:
                    intents.append(intent)

        return intents

    def __repr__(self) -> str:
        return "IntentDetection()"

