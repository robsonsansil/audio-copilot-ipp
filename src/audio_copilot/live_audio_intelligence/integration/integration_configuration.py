"""
I-105.7 — Final Integration

integration_configuration.py

Configuração oficial da integração final do
Live Audio Intelligence.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class IntegrationConfiguration:
    """
    Configuração da integração final.

    Define quais validações deverão ser executadas durante
    a integração do Live Audio Intelligence.
    """

    validate_modules: bool = True

    validate_pipelines: bool = True

    validate_api: bool = True

    validate_assistances: bool = True

    validate_context_engine: bool = True

    validate_audio_analysis: bool = True

    validate_intent_detection: bool = True

    validate_models: bool = True

    generate_report: bool = True

    stop_on_first_error: bool = True

    enabled_modules: list[str] = field(default_factory=list)

    metadata: dict[str, str] = field(default_factory=dict)

    @property
    def total_validations(self) -> int:
        """
        Retorna a quantidade de validações habilitadas.
        """

        validations = (
            self.validate_modules,
            self.validate_pipelines,
            self.validate_api,
            self.validate_assistances,
            self.validate_context_engine,
            self.validate_audio_analysis,
            self.validate_intent_detection,
            self.validate_models,
        )

        return sum(validations)

    @property
    def report_enabled(self) -> bool:
        """
        Indica se o relatório final deverá ser gerado.
        """

        return self.generate_report

    def enable_module(self, module_name: str) -> None:
        """
        Habilita um módulo para integração.
        """

        if module_name not in self.enabled_modules:
            self.enabled_modules.append(module_name)

    def disable_module(self, module_name: str) -> None:
        """
        Remove um módulo da integração.
        """

        if module_name in self.enabled_modules:
            self.enabled_modules.remove(module_name)

    def is_module_enabled(self, module_name: str) -> bool:
        """
        Verifica se um módulo está habilitado.

        Quando nenhum módulo foi explicitamente informado,
        considera-se que todos estão habilitados.
        """

        if not self.enabled_modules:
            return True

        return module_name in self.enabled_modules

    def set_metadata(self, key: str, value: str) -> None:
        """
        Adiciona um metadado.
        """

        self.metadata[key] = value

    def get_metadata(self, key: str, default: str | None = None) -> str | None:
        """
        Obtém um metadado.
        """

        return self.metadata.get(key, default)

    def clear_metadata(self) -> None:
        """
        Remove todos os metadados.
        """

        self.metadata.clear()

    def reset(self) -> None:
        """
        Restaura a configuração padrão.
        """

        self.validate_modules = True
        self.validate_pipelines = True
        self.validate_api = True
        self.validate_assistances = True
        self.validate_context_engine = True
        self.validate_audio_analysis = True
        self.validate_intent_detection = True
        self.validate_models = True

        self.generate_report = True
        self.stop_on_first_error = True

        self.enabled_modules.clear()
        self.metadata.clear()

