"""
Audio Copilot

I-105.2 — Audio Analysis
Component: Stick Attack Detector

Responsável pela detecção de ataques de baqueta nos
eventos provenientes do Continuous Monitoring.

Este componente não toma decisões.

Sua única responsabilidade é transformar um
AudioEvent em uma Evidence.
"""

from __future__ import annotations

from live_audio_intelligence.models.audio_event import AudioEvent
from live_audio_intelligence.models.evidence import Evidence


class StickAttackDetector:
    """
    Detecta evidências de ataques de baqueta em um AudioEvent.

    Este componente apenas converte um AudioEvent
    em uma Evidence representando uma detecção de
    ataque de baqueta.

    Nenhuma regra de negócio é aplicada nesta camada.
    """

    def analyze(self, event: AudioEvent) -> Evidence:
        """
        Executa a detecção de ataque de baqueta.

        Parameters
        ----------
        event:
            Evento recebido do Continuous Monitoring.

        Returns
        -------
        Evidence
            Evidência produzida pela detecção de ataque de baqueta.
        """

        return Evidence(
            evidence_type="stick_attack",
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
        return "StickAttackDetector()"

