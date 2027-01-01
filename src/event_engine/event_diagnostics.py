"""
Audio Copilot
-----------------
I-101 - Event Engine

Realiza diagnósticos
sobre o funcionamento
do Event Engine.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)

from event_engine.event_metrics import (
    EventMetrics,
)


@dataclass(
    slots=True,
)
class EventDiagnostics:
    """
    Analisa o estado
    do Event Engine.
    """

    metrics: EventMetrics = field(
        default_factory=(
            EventMetrics
        ),
    )

    warnings: list[
        str
    ] = field(
        default_factory=list,
    )

    errors: list[
        str
    ] = field(
        default_factory=list,
    )

    def analyze(
        self,
    ) -> None:
        """
        Executa as
        verificações.
        """

        self.clear()

        if (
            self.metrics.events_generated
            == 0
        ):
            self.warnings.append(
                (
                    "Nenhum evento "
                    "foi gerado."
                )
            )

        if (
            self.metrics.translations
            == 0
        ):
            self.warnings.append(
                (
                    "Nenhuma tradução "
                    "foi realizada."
                )
            )

        if (
            self.metrics.pipeline_executions
            == 0
        ):
            self.warnings.append(
                (
                    "Pipeline nunca "
                    "executado."
                )
            )

        if (
            self.metrics.has_errors
        ):
            self.errors.append(
                (
                    "Ocorreram erros "
                    "durante o "
                    "processamento."
                )
            )

    @property
    def has_warnings(
        self,
    ) -> bool:
        """
        Existem avisos.
        """

        return (
            len(
                self.warnings
            )
            > 0
        )

    @property
    def has_errors(
        self,
    ) -> bool:
        """
        Existem erros.
        """

        return (
            len(
                self.errors
            )
            > 0
        )

    @property
    def is_healthy(
        self,
    ) -> bool:
        """
        Engine está
        saudável.
        """

        return (
            not self.has_errors
        )

    def report(
        self,
    ) -> dict[
        str,
        object,
    ]:
        """
        Retorna um
        relatório.
        """

        return {
            "healthy": (
                self.is_healthy
            ),
            "warnings": (
                self.warnings.copy()
            ),
            "errors": (
                self.errors.copy()
            ),
            "metrics": (
                self.metrics.to_dict()
            ),
        }

    def clear(
        self,
    ) -> None:
        """
        Limpa os
        diagnósticos.
        """

        self.warnings.clear()

        self.errors.clear()

