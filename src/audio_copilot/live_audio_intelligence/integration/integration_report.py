"""
I-105.7 — Final Integration

integration_report.py

Geração do relatório oficial da integração do
Live Audio Intelligence.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from .integration_configuration import IntegrationConfiguration
from .integration_status import IntegrationStatus
from .module_registry import ModuleRegistry
from .pipeline_validator import PipelineValidator


@dataclass(slots=True)
class IntegrationReport:
    """
    Representa o relatório final da integração.
    """

    generated_at: datetime = field(default_factory=datetime.now)

    configuration: dict = field(default_factory=dict)

    status: dict = field(default_factory=dict)

    modules: list[str] = field(default_factory=list)

    pipelines: list[str] = field(default_factory=list)

    summary: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        """
        Retorna o relatório em formato dicionário.
        """

        return {
            "generated_at": self.generated_at,
            "configuration": self.configuration,
            "status": self.status,
            "modules": self.modules,
            "pipelines": self.pipelines,
            "summary": self.summary,
        }


class IntegrationReportBuilder:
    """
    Responsável por construir o relatório oficial
    da integração.
    """

    def __init__(
        self,
        configuration: IntegrationConfiguration,
        status: IntegrationStatus,
        registry: ModuleRegistry,
        pipeline_validator: PipelineValidator,
    ) -> None:

        self._configuration = configuration
        self._status = status
        self._registry = registry
        self._pipeline_validator = pipeline_validator

    def build(self) -> IntegrationReport:
        """
        Constrói o relatório final.
        """

        report = IntegrationReport()

        report.configuration = {
            "total_validations": self._configuration.total_validations,
            "generate_report": self._configuration.generate_report,
            "stop_on_first_error": self._configuration.stop_on_first_error,
            "enabled_modules": list(
                self._configuration.enabled_modules
            ),
            "metadata": dict(self._configuration.metadata),
        }

        report.status = self._status.summary

        report.modules = list(
            self._registry.list_names()
        )

        report.pipelines = [
            pipeline.name
            for pipeline in self._pipeline_validator.pipelines
        ]

        report.summary = {
            "total_modules": self._registry.total_modules,
            "total_pipelines": self._pipeline_validator.total_pipelines,
            "validated_modules": self._status.validated_modules,
            "failed_modules": self._status.failed_modules,
            "progress": self._status.progress,
            "success": self._status.is_success,
        }

        return report

