"""
I-105.7 — Final Integration

final_integration.py

Orquestrador oficial da integração final do
Live Audio Intelligence.
"""

from __future__ import annotations

from .exceptions import (
    IntegrationNotReadyError,
)
from .integration_configuration import (
    IntegrationConfiguration,
)
from .integration_report import (
    IntegrationReport,
    IntegrationReportBuilder,
)
from .integration_status import (
    IntegrationStatus,
)
from .integration_validator import (
    IntegrationValidator,
)
from .module_registry import (
    ModuleRegistry,
)
from .pipeline_validator import (
    PipelineValidator,
)


class FinalIntegration:
    """
    Responsável por orquestrar toda a integração do
    Live Audio Intelligence.

    Este componente representa a última etapa do I-105.

    Responsabilidades:

    - validar configuração;
    - validar pipelines;
    - atualizar o status;
    - gerar o relatório final.

    Não executa IA.
    Não toma decisões.
    Não envia comandos para a console.
    """

    def __init__(
        self,
        configuration: IntegrationConfiguration | None = None,
    ) -> None:

        self.configuration = (
            configuration
            if configuration is not None
            else IntegrationConfiguration()
        )

        self.status = IntegrationStatus()

        self.registry = ModuleRegistry()

        self.pipeline_validator = PipelineValidator()

        self.validator = IntegrationValidator(
            self.configuration,
            self.status,
        )

    @property
    def ready(self) -> bool:
        """
        Indica se a integração está pronta.
        """

        return (
            self.registry.total_modules > 0
            and self.pipeline_validator.total_pipelines > 0
        )

    def register_module(
        self,
        name: str,
        instance: object,
    ) -> None:
        """
        Registra um módulo.
        """

        self.registry.register(
            name,
            instance,
        )

    def register_pipeline(self, pipeline) -> None:
        """
        Registra um pipeline.
        """

        self.pipeline_validator.register(
            pipeline,
        )

    def validate(self) -> bool:
        """
        Executa todas as validações.
        """

        self.validator.validate()

        self.pipeline_validator.validate()

        return True

    def execute(self) -> IntegrationReport:
        """
        Executa a integração completa.
        """

        if not self.ready:
            raise IntegrationNotReadyError(
                "A integração ainda não está pronta."
            )

        self.status.start()

        self.validate()

        self.status.total_modules = (
            self.registry.total_modules
        )

        self.status.validated_modules = (
            self.registry.total_modules
        )

        self.status.finish_success()

        builder = IntegrationReportBuilder(
            self.configuration,
            self.status,
            self.registry,
            self.pipeline_validator,
        )

        return builder.build()

    def reset(self) -> None:
        """
        Reinicia completamente a integração.
        """

        self.status.reset()

        self.registry.clear()

        self.pipeline_validator.clear()

