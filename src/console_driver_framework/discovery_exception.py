"""
Audio Copilot

I-110.6 — Discovery Exceptions

Define as exceções oficiais utilizadas pelo Discovery do
Console Driver Framework.

Este módulo concentra todas as exceções relacionadas ao processo
de descoberta de consoles digitais dentro do Framework.

Nesta etapa (I-110.6), as exceções abrangem apenas a validação da
estrutura básica do Discovery e de suas operações.

Autor: Audio Copilot
"""

from __future__ import annotations


class DiscoveryError(Exception):
    """
    Exceção base do Discovery.

    Todas as exceções específicas relacionadas ao Discovery deverão
    herdar desta classe.
    """


class InvalidDiscoveryError(DiscoveryError):
    """
    Exceção lançada quando uma instância de Discovery é inválida
    ou inexistente.
    """


class DiscoveryInitializationError(DiscoveryError):
    """
    Exceção lançada quando ocorre uma falha durante a
    inicialização de uma operação de Discovery.
    """

