"""
Audio Copilot

I-110.7 — Transport Exceptions

Define as exceções oficiais utilizadas pelo Transport do
Console Driver Framework.

Este módulo concentra todas as exceções relacionadas ao transporte
de comunicação dentro do Framework.

Nesta etapa (I-110.7), as exceções abrangem apenas a validação da
estrutura básica do Transport e de suas operações.

Autor: Audio Copilot
"""

from __future__ import annotations


class TransportError(Exception):
    """
    Exceção base do Transport.

    Todas as exceções específicas relacionadas ao Transport deverão
    herdar desta classe.
    """


class InvalidTransportError(TransportError):
    """
    Exceção lançada quando uma instância de Transport é inválida
    ou inexistente.
    """


class TransportInitializationError(TransportError):
    """
    Exceção lançada quando ocorre uma falha durante a
    inicialização de um Transport.
    """
