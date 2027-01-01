"""
Audio Copilot

I-110.10 — Mock Driver Exceptions

Define as exceções oficiais utilizadas pelo Mock Driver Manager do
Console Driver Framework.

Este módulo concentra todas as exceções relacionadas ao Driver de
Referência (Mock) dentro do Framework.

Nesta etapa (I-110.10), as exceções abrangem apenas a validação da
estrutura básica do Mock Driver e de suas operações.

Autor: Audio Copilot
"""

from __future__ import annotations


class MockDriverError(Exception):
    """
    Exceção base do Mock Driver Manager.

    Todas as exceções específicas relacionadas ao Mock Driver
    deverão herdar desta classe.
    """


class InvalidMockDriverError(MockDriverError):
    """
    Exceção lançada quando uma instância de MockDriver é inválida
    ou inexistente.
    """


class MockDriverInitializationError(MockDriverError):
    """
    Exceção lançada quando ocorre uma falha durante a
    inicialização de um Mock Driver.
    """
