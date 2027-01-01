"""
Audio Copilot

I-105.2 — Audio Analysis
Component: Pick Detector

Responsável pela detecção de palhetadas nos eventos
provenientes do Continuous Monitoring.

Este componente não toma decisões.

Sua única responsabilidade é transformar um
AudioEvent em uma Evidence.
"""

from __future__ import annotations

from live_audio_intelligence.models.audio_event import AudioEvent
from live_audio_intelligence.models.evidence import Evidence


class PickDetector:
    """
    Detecta evidências de palhetadas em um AudioEvent.

    Este componente apenas converte um AudioEvent
    em uma Evidence representando uma detecção de
    palhetada.

    Nenhuma regra de negócio é aplicada nesta camada.
    """

    def analyze(self, event: AudioEvent) -> Evidence:
        """
        Executa a detecção de palhetada.

        Parameters
        ----------
        event:
            Evento recebido do Continuous Monitoring.

        Returns
        -------
        Evidence
            Evidência produzida pela detecção de palhetada.
        """

        return Evidence(
            evidence_type="pick",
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
        return "PickDetector()"

