"""
Audio Copilot
-----------------
I-101 - Event Engine

Coleta métricas de
execução do Event
Engine.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
)


@dataclass(
    slots=True,
)
class EventMetrics:
    """
    Armazena as
    métricas do
    processamento.
    """

    events_generated: int = (
        0
    )

    translations: int = (
        0
    )

    pipeline_executions: int = (
        0
    )

    errors: int = (
        0
    )

    def register_event(
        self,
    ) -> None:
        """
        Registra um
        evento
        gerado.
        """

        self.events_generated += (
            1
        )

    def register_translation(
        self,
    ) -> None:
        """
        Registra uma
        tradução de
        alteração.
        """

        self.translations += (
            1
        )

    def register_pipeline(
        self,
    ) -> None:
        """
        Registra uma
        execução do
        pipeline.
        """

        self.pipeline_executions += (
            1
        )

    def register_error(
        self,
    ) -> None:
        """
        Registra um
        erro.
        """

        self.errors += (
            1
        )

    @property
    def has_errors(
        self,
    ) -> bool:
        """
        Indica se houve
        erros.
        """

        return (
            self.errors
            > 0
        )

    @property
    def total_operations(
        self,
    ) -> int:
        """
        Total de
        operações
        realizadas.
        """

        return (
            self.events_generated
            + self.translations
            + self.pipeline_executions
        )

    def to_dict(
        self,
    ) -> dict[
        str,
        int,
    ]:
        """
        Exporta as
        métricas.
        """

        return {
            "events_generated": (
                self.events_generated
            ),
            "translations": (
                self.translations
            ),
            "pipeline_executions": (
                self.pipeline_executions
            ),
            "errors": (
                self.errors
            ),
            "total_operations": (
                self.total_operations
            ),
        }

    def clear(
        self,
    ) -> None:
        """
        Reinicia todas
        as métricas.
        """

        self.events_generated = (
            0
        )

        self.translations = (
            0
        )

        self.pipeline_executions = (
            0
        )

        self.errors = (
            0
        )

