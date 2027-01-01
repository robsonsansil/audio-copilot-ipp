"""
Audio Copilot

I-110.8 — Capability Exceptions

Define as exceções oficiais utilizadas pelo Capability Manager do
Console Driver Framework.

Este módulo concentra todas as exceções relacionadas ao gerenciamento
das Capabilities dentro do Framework.

Nesta etapa (I-110.8), as exceções abrangem apenas a validação da
estrutura básica da Capability e de suas operações.

Autor: Audio Copilot
"""

from __future__ import annotations


class CapabilityError(Exception):
    """
    Exceção base do Capability Manager.

    Todas as exceções específicas relacionadas às Capabilities
    deverão herdar desta classe.
    """


class InvalidCapabilityError(CapabilityError):
    """
    Exceção lançada quando uma instância de Capability é inválida
    ou inexistente.
    """


class CapabilityInitializationError(CapabilityError):
    """
    Exceção lançada quando ocorre uma falha durante a
    inicialização de uma Capability.
    """
