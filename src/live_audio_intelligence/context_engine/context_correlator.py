"""
Audio Copilot

I-105.4 — Context Engine
Component: Context Correlator

Responsável por correlacionar múltiplos objetos Intent
e agrupá-los para interpretação do contexto atual.

Este componente não interpreta o contexto.

Este componente não produz Context.

Sua única responsabilidade é correlacionar intenções.
"""

from __future__ import annotations

from dataclasses import dataclass

from live_audio_intelligence.models.intent import Intent


@dataclass(slots=True)
class ContextCorrelator:
    """
    Correlaciona intenções compatíveis.

    Nesta primeira implementação, todas as intenções
    recebidas são consideradas pertencentes ao mesmo
    grupo de correlação.

    A lógica poderá evoluir futuramente sem alterar
    sua interface pública.
    """

    def correlate(
        self,
        intents: list[Intent],
    ) -> list[list[Intent]]:
        """
        Correlaciona múltiplas intenções.

        Parameters
        ----------
        intents:
            Lista de intenções produzidas pelo
            Intent Detection.

        Returns
        -------
        list[list[Intent]]
            Lista de grupos correlacionados.
        """

        if not intents:
            return []

        return [intents]

    def __repr__(self) -> str:
        return "ContextCorrelator()"

