"""
Audio Copilot

I-105.2 — Audio Analysis
Component: Handling Noise Detector

Responsável pela detecção de ruído de manuseio nos
eventos provenientes do Continuous Monitoring.

Este componente não toma decisões.

Sua única responsabilidade é transformar um
AudioEvent em uma Evidence.
"""

from __future__ import annotations

from live_audio_intelligence.models.audio_event import AudioEvent
from live_audio_intelligence.models.evidence import Evidence


class HandlingNoiseDetector:
    """
    Detecta evidências de ruído de manuseio em um AudioEvent.

    Este componente apenas converte um AudioEvent
    em uma Evidence representando uma detecção de
    ruído de manuseio.

    Nenhuma regra de negócio é aplicada nesta camada.
    """

    def analyze(self, event: AudioEvent) -> Evidence:
        """
        Executa a detecção de ruído de manuseio.

        Parameters
        ----------
        event:
            Evento recebido do Continuous Monitoring.

        Returns
        -------
        Evidence
            Evidência produzida pela detecção de
            ruído de manuseio.
        """

        return Evidence(
            evidence_type="handling_noise",
            channel=event.channel,
            value=event.intensity,
            confidence=1.0,
            timestamp=event.timestamp,
            metadata={
                "source": self.__class__.__name__,
                "event_type": event.event_type,
            },
        )

    def __repr__(self) -> str:
        return "HandlingNoiseDetector()"

