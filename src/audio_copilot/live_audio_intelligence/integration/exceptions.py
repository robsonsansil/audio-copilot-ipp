"""
I-105.7 — Final Integration

exceptions.py

Exceções oficiais utilizadas pelo módulo de integração do
Live Audio Intelligence.
"""

from __future__ import annotations


class IntegrationError(Exception):
    """
    Exceção base da integração.
    """


class ConfigurationError(IntegrationError):
    """
    Configuração inválida da integração.
    """


class IntegrationValidationError(IntegrationError):
    """
    A integração falhou durante o processo de validação.
    """


class IntegrationNotReadyError(IntegrationError):
    """
    A integração ainda não está pronta para ser executada.
    """


class ModuleAlreadyRegisteredError(IntegrationError):
    """
    O módulo informado já foi registrado.
    """


class ModuleNotRegisteredError(IntegrationError):
    """
    O módulo informado não está registrado.
    """


class PipelineValidationError(IntegrationError):
    """
    O pipeline informado é inválido ou falhou na validação.
    """


class ReportGenerationError(IntegrationError):
    """
    Erro durante a geração do relatório final da integração.
    """

