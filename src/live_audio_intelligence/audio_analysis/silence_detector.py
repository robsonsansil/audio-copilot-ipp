"""
Audio Copilot

I-105.2 — Audio Analysis
Component: Silence Detector

Responsável pela detecção de silêncio nos eventos
provenientes do Continuous Monitoring.

Este componente não toma decisões.

Sua única responsabilidade é transformar um
AudioEvent em uma Evidence.
"""

from __future__ import annotations

from live_audio_intelligence.models.audio_event import AudioEvent
from live_audio_intelligence.models.evidence import Evidence


class SilenceDetector:
    """
    Detecta evidências de silêncio em um AudioEvent.

    Este componente apenas converte um AudioEvent
    em uma Evidence representando uma detecção de
    silêncio.

    Nenhuma regra de negócio é aplicada nesta camada.
    """

    def analyze(self, event: AudioEvent) -> Evidence:
        """
        Executa a detecção de silêncio.

        Parameters
        ----------
        event:
            Evento recebido do Continuous Monitoring.

        Returns
        -------
        Evidence
            Evidência produzida pela detecção de silêncio.
        """

        return Evidence(
            evidence_type="silence",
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
        return "SilenceDetector()"

