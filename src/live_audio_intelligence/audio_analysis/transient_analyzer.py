"""
Audio Copilot

I-105.2 — Audio Analysis
Component: Transient Analyzer

Responsável pela análise de transientes dos eventos
provenientes do Continuous Monitoring.

Este componente não toma decisões.

Sua única responsabilidade é transformar um
AudioEvent em uma Evidence.
"""

from __future__ import annotations

from live_audio_intelligence.models.audio_event import AudioEvent
from live_audio_intelligence.models.evidence import Evidence


class TransientAnalyzer:
    """
    Analisa transientes presentes em um AudioEvent.

    Este componente apenas converte um AudioEvent
    em uma Evidence representando o resultado da
    análise de transientes.

    Nenhuma regra de negócio é aplicada nesta camada.
    """

    def analyze(self, event: AudioEvent) -> Evidence:
        """
        Executa a análise de transientes do evento.

        Parameters
        ----------
        event:
            Evento recebido do Continuous Monitoring.

        Returns
        -------
        Evidence
            Evidência produzida pela análise de transientes.
        """

        return Evidence(
            evidence_type="transient",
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
        return "TransientAnalyzer()"

