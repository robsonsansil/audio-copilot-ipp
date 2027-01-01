"""
Audio Copilot

I-105.4 — Context Engine
Component: Context Builder

Responsável por construir objetos Context a partir das
informações produzidas pelos detectores de contexto.

Este componente não interpreta intenções.

Este componente não calcula probabilidades.

Este componente não toma decisões.

Sua única responsabilidade é centralizar a criação de
objetos Context.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any

from live_audio_intelligence.models.context import Context


@dataclass(slots=True)
class ContextBuilder:
    """
    Constrói objetos Context.

    Centraliza a criação dos objetos utilizados pelo
    Context Engine, mantendo um único ponto de construção
    dentro do módulo.
    """

    def build(
        self,
        context_type: str,
        confidence: float,
        metadata: dict[str, Any] | None = None,
        timestamp: datetime | None = None,
    ) -> Context:
        """
        Constrói um objeto Context.

        Parameters
        ----------
        context_type:
            Tipo do contexto.

        confidence:
            Confiança atribuída ao contexto.

        metadata:
            Metadados opcionais.

        timestamp:
            Instante do contexto. Caso não informado,
            utiliza o instante atual.

        Returns
        -------
        Context
            Objeto Context criado.
        """

        if metadata is None:
            metadata = {}

        if timestamp is None:
            timestamp = datetime.now(UTC)

        return Context(
            context_type=context_type,
            confidence=confidence,
            timestamp=timestamp,
            metadata=metadata,
        )

    def __repr__(self) -> str:
        return "ContextBuilder()"

