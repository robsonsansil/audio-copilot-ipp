"""
Audio Copilot

I-110.9 — Health Exceptions

Define as exceções oficiais utilizadas pelo Health Manager do
Console Driver Framework.

Este módulo concentra todas as exceções relacionadas ao
monitoramento de saúde dos componentes dentro do Framework.

Nesta etapa (I-110.9), as exceções abrangem apenas a validação da
estrutura básica do Health e de suas operações.

Autor: Audio Copilot
"""

from __future__ import annotations


class HealthError(Exception):
    """
    Exceção base do Health Manager.

    Todas as exceções específicas relacionadas ao Health deverão
    herdar desta classe.
    """


class InvalidHealthError(HealthError):
    """
    Exceção lançada quando uma instância de Health é inválida
    ou inexistente.
    """


class HealthInitializationError(HealthError):
    """
    Exceção lançada quando ocorre uma falha durante a
    inicialização de um Health.
    """
