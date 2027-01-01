"""
Audio Copilot

I-105.4 — Context Engine

Orquestrador principal do Context Engine.

Responsabilidades:
- receber objetos Intent;
- correlacionar intenções;
- estabilizar intenções;
- calcular probabilidade;
- identificar o contexto atual;
- produzir objetos Context.

Este componente não executa ações.

Este componente não controla equipamentos.

Este componente apenas orquestra os componentes do
Context Engine.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from live_audio_intelligence.context_engine.announcement_context_detector import (
    AnnouncementContextDetector,
)
from live_audio_intelligence.context_engine.communion_context_detector import (
    CommunionContextDetector,
)
from live_audio_intelligence.context_engine.context_correlator import (
    ContextCorrelator,
)
from live_audio_intelligence.context_engine.context_probability_calculator import (
    ContextProbabilityCalculator,
)
from live_audio_intelligence.context_engine.context_stabilizer import (
    ContextStabilizer,
)
from live_audio_intelligence.context_engine.prayer_context_detector import (
    PrayerContextDetector,
)
from live_audio_intelligence.context_engine.sermon_context_detector import (
    SermonContextDetector,
)
from live_audio_intelligence.context_engine.worship_context_detector import (
    WorshipContextDetector,
)
from live_audio_intelligence.models.context import Context
from live_audio_intelligence.models.intent import Intent


@dataclass(slots=True)
class ContextEngine:
    """
    Orquestrador principal do Context Engine.
    """

    correlator: ContextCorrelator = field(
        default_factory=ContextCorrelator
    )

    stabilizer: ContextStabilizer = field(
        default_factory=ContextStabilizer
    )

    probability_calculator: ContextProbabilityCalculator = field(
        default_factory=ContextProbabilityCalculator
    )

    detectors: tuple = field(
        default_factory=lambda: (
            WorshipContextDetector(),
            PrayerContextDetector(),
            SermonContextDetector(),
            CommunionContextDetector(),
            AnnouncementContextDetector(),
        )
    )

    def process(
        self,
        intents: list[Intent],
    ) -> list[Context]:
        """
        Processa uma coleção de Intent.

        Parameters
        ----------
        intents:
            Intenções produzidas pelo Intent Detection.

        Returns
        -------
        list[Context]
            Contextos produzidos.
        """

        groups = self.correlator.correlate(intents)

        contexts: list[Context] = []

        for group in groups:

            stable_group = self.stabilizer.stabilize(group)

            probability = (
                self.probability_calculator.calculate(
                    stable_group
                )
            )

            for detector in self.detectors:

                context = detector.detect(
                    intents=stable_group,
                    probability=probability,
                )

                if context is not None:
                    contexts.append(context)

        return contexts

    def __repr__(self) -> str:
        return (
            "ContextEngine("
            f"detectors={len(self.detectors)})"
        )

