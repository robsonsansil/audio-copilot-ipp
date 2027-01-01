"""
Audio Copilot

I-105.2 — Audio Analysis
Component: Evidence Builder

Responsável por padronizar a criação de objetos
Evidence produzidos pelo módulo Audio Analysis.

Este componente não realiza análises.

Este componente não toma decisões.

Sua única responsabilidade é construir objetos
Evidence utilizando exclusivamente os modelos
oficiais definidos no I-105.1.
"""

from __future__ import annotations

from live_audio_intelligence.models.audio_event import AudioEvent
from live_audio_intelligence.models.evidence import Evidence


class EvidenceBuilder:
    """
    Constrói objetos Evidence a partir de um AudioEvent.

    O objetivo deste componente é centralizar a criação
    das evidências produzidas pelo Audio Analysis,
    garantindo um formato único para todos os analisadores
    e detectores.

    Nenhuma regra de negócio é aplicada nesta camada.
    """

    def build(
        self,
        event: AudioEvent,
        evidence_type: str,
        confidence: float = 1.0,
    ) -> Evidence:
        """
        Cria uma nova Evidence.

        Parameters
        ----------
        event:
            Evento recebido do Continuous Monitoring.

        evidence_type:
            Tipo da evidência produzida.

        confidence:
            Grau de confiança da evidência.

        Returns
        -------
        Evidence
            Objeto oficial Evidence definido no I-105.1.
        """

        return Evidence(
            evidence_type=evidence_type,
            channel=event.channel,
            value=event.intensity,
            confidence=confidence,
            timestamp=event.timestamp,
            metadata={
                "source": self.__class__.__name__,
                "event_type": event.event_type,
            },
        )

    def __repr__(self) -> str:
        return "EvidenceBuilder()"

