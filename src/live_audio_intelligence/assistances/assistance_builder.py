"""
Audio Copilot

I-105.5 — Live Audio Intelligence
Module: Assistance Builder

Responsável por transformar um Context em uma Assistance.

Este módulo não executa assistências.

Este módulo não consulta a console.

Este módulo apenas cria objetos oficiais Assistance a partir
do contexto operacional identificado pelo Context Engine.
"""

from __future__ import annotations

from live_audio_intelligence.models.assistance import Assistance
from live_audio_intelligence.models.context import Context


class AssistanceBuilder:
    """
    Constrói objetos oficiais Assistance.

    O AssistanceBuilder é responsável apenas pela criação
    dos objetos de transporte utilizados pelo módulo
    Assistances.

    Nenhuma regra de negócio deve ser implementada nesta
    classe.
    """

    def build(
        self,
        context: Context,
    ) -> Assistance:
        """
        Constrói uma Assistance a partir de um Context.

        Parameters
        ----------
        context:
            Contexto operacional identificado pelo
            Context Engine.

        Returns
        -------
        Assistance
            Modelo oficial de assistência.
        """

        return Assistance(
            name=context.context_type,
            enabled=True,
            metadata={
                "context": context.context_type,
                "confidence": context.confidence,
            },
        )

    def __repr__(self) -> str:
        return "AssistanceBuilder()"

