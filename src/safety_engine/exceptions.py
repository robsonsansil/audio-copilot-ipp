"""
exceptions.py

Exceções oficiais do Safety Engine.

Este módulo concentra todas as exceções utilizadas pelo Safety Engine,
permitindo tratamento consistente de erros e mantendo o módulo
independente das demais camadas da plataforma.
"""

from __future__ import annotations


class SafetyEngineError(Exception):
    """
    Exceção base do Safety Engine.
    """


class InvalidSafetyRuleError(SafetyEngineError):
    """
    Regra de segurança inválida.
    """


class InvalidSafetyConfigurationError(SafetyEngineError):
    """
    Configuração do Safety Engine inválida.
    """


class InvalidSafetyResultError(SafetyEngineError):
    """
    Resultado de validação inválido.
    """

