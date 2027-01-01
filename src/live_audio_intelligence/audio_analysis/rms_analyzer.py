"""
Audio Copilot

I-105.2 — Audio Analysis
Component: RMS Analyzer

Responsável pela análise de RMS dos eventos
provenientes do Continuous Monitoring.

Este componente não toma decisões.

Sua única responsabilidade é transformar um
AudioEvent em uma Evidence.
"""

from __future__ import annotations

from live_audio_intelligence.models.audio_event import AudioEvent
from live_audio_intelligence.models.evidence import Evidence


class RMSAnalyzer:
    """
    Analisa eventos relacionados ao nível RMS.

    Não interpreta intenções nem executa ações.
    Apenas produz uma Evidence baseada no
    AudioEvent recebido.
    """

    def analyze(self, event: AudioEvent) -> Evidence:
        """
        Converte um AudioEvent em uma Evidence
        de análise RMS.

        Parameters
        ----------
        event:
            Evento recebido do Continuous Monitoring.

        Returns
        -------
        Evidence
            Evidência produzida pela análise RMS.
        """

        return Evidence(
            evidence_type="rms",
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
        return "RMSAnalyzer()"

