"""
Audio Copilot

I-110.3 — Registry Exceptions

Define as exceções oficiais utilizadas pelo Plugin Registry do
Console Driver Framework.

Este módulo concentra todas as exceções relacionadas ao registro
de Plugins dentro do Framework.

Nesta etapa (I-110.3), as exceções abrangem apenas a validação da
estrutura básica do Registry e de suas entradas.

Autor: Audio Copilot
"""

from __future__ import annotations


class RegistryError(Exception):
    """
    Exceção base do Plugin Registry.

    Todas as exceções específicas relacionadas ao Registry deverão
    herdar desta classe.
    """


class InvalidRegistryEntryError(RegistryError):
    """
    Exceção lançada quando uma entrada do Registry é inválida
    ou inexistente.
    """


class RegistryInitializationError(RegistryError):
    """
    Exceção lançada quando ocorre uma falha durante a
    inicialização do Plugin Registry.
    """

