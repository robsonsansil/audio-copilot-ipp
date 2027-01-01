"""
Audio Copilot

I-110.5 — Connection Exceptions

Define as exceções oficiais utilizadas pelo Connection Manager do
Console Driver Framework.

Este módulo concentra todas as exceções relacionadas ao gerenciamento
de conexões dentro do Framework.

Nesta etapa (I-110.5), as exceções abrangem apenas a validação da
estrutura básica da Connection e de suas operações.

Autor: Audio Copilot
"""

from __future__ import annotations


class ConnectionError(Exception):
    """
    Exceção base do Connection Manager.

    Todas as exceções específicas relacionadas às conexões deverão
    herdar desta classe.
    """


class InvalidConnectionError(ConnectionError):
    """
    Exceção lançada quando uma instância de Connection é inválida
    ou inexistente.
    """


class ConnectionInitializationError(ConnectionError):
    """
    Exceção lançada quando ocorre uma falha durante a
    inicialização de uma Connection.
    """

