"""
I-105.7 — Final Integration

integration_validator.py

Responsável por validar a configuração da integração do
Live Audio Intelligence.

Este componente NÃO executa a integração.

Sua única responsabilidade é validar se a configuração
permite que a integração seja iniciada.
"""

from __future__ import annotations

from .exceptions import (
    ConfigurationError,
    IntegrationValidationError,
)
from .integration_configuration import IntegrationConfiguration
from .integration_status import IntegrationStatus


class IntegrationValidator:
    """
    Validador oficial da integração.
    """

    def __init__(
        self,
        configuration: IntegrationConfiguration,
        status: IntegrationStatus,
    ) -> None:
        self._configuration = configuration
        self._status = status

    @property
    def configuration(self) -> IntegrationConfiguration:
        """
        Retorna a configuração utilizada.
        """
        return self._configuration

    @property
    def status(self) -> IntegrationStatus:
        """
        Retorna o status da integração.
        """
        return self._status

    def validate(self) -> bool:
        """
        Executa todas as validações.

        Returns
        -------
        bool
            True quando todas as validações forem aprovadas.

        Raises
        ------
        ConfigurationError
            Quando a configuração for inválida.

        IntegrationValidationError
            Quando alguma validação falhar.
        """

        self._validate_configuration()

        if self._configuration.total_validations == 0:
            raise IntegrationValidationError(
                "Nenhuma validação foi habilitada."
            )

        return True

    def _validate_configuration(self) -> None:
        """
        Valida a configuração da integração.
        """

        configuration = self._configuration

        if configuration.total_validations < 0:
            raise ConfigurationError(
                "Quantidade de validações inválida."
            )

        if not isinstance(configuration.enabled_modules, list):
            raise ConfigurationError(
                "'enabled_modules' deve ser uma lista."
            )

        if not isinstance(configuration.metadata, dict):
            raise ConfigurationError(
                "'metadata' deve ser um dicionário."
            )

