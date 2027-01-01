"""
Audio Copilot

I-110.2 — Plugin Exceptions

Define as exceções oficiais utilizadas pelos Console Driver Plugins.

Este módulo concentra todas as exceções relacionadas ao contrato
dos plugins do Console Driver Framework.

Nesta etapa (I-110.2), as exceções abrangem apenas a validação da
estrutura básica do plugin e sua inicialização.

Autor: Audio Copilot
"""

from __future__ import annotations


class PluginError(Exception):
    """
    Exceção base dos Console Driver Plugins.

    Todas as exceções específicas relacionadas aos plugins deverão
    herdar desta classe.
    """


class InvalidPluginError(PluginError):
    """
    Exceção lançada quando uma instância de Plugin é inválida
    ou inexistente.
    """


class PluginInitializationError(PluginError):
    """
    Exceção lançada quando ocorre uma falha durante a
    inicialização de um Console Driver Plugin.
    """

