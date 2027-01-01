"""
Audio Copilot

I-105.4 — Context Engine
Component: Context Stabilizer

Responsável por estabilizar mudanças de contexto ao longo
do tempo, reduzindo oscilações entre contextos consecutivos.

Este componente não interpreta intenções.

Este componente não produz objetos Context.

Sua única responsabilidade é estabilizar a sequência de
intenções antes da identificação do contexto.
"""

from __future__ import annotations

from dataclasses import dataclass

from live_audio_intelligence.models.intent import Intent


@dataclass(slots=True)
class ContextStabilizer:
    """
    Estabiliza conjuntos de intenções.

    Nesta primeira implementação, nenhuma alteração é
    realizada. As intenções são simplesmente preservadas.

    Estratégias mais sofisticadas poderão ser implementadas
    futuramente (histerese, janelas temporais, filtros,
    persistência mínima etc.) sem alterar a interface pública.
    """

    def stabilize(
        self,
        intents: list[Intent],
    ) -> list[Intent]:
        """
        Estabiliza uma coleção de intenções.

        Parameters
        ----------
        intents:
            Intenções correlacionadas.

        Returns
        -------
        list[Intent]
            Lista estabilizada de intenções.
        """

        return intents

    def __repr__(self) -> str:
        return "ContextStabilizer()"

