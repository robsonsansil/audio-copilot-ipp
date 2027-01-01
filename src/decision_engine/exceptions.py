"""
exceptions.py

Exceções utilizadas pelo Decision Engine.

Este módulo concentra todas as exceções específicas do Decision Engine,
permitindo que as demais classes utilizem erros sem depender de
exceções genéricas da linguagem.

Todas as exceções derivam de DecisionEngineError.
"""

from __future__ import annotations


class DecisionEngineError(Exception):
    """
    Classe base para todas as exceções do Decision Engine.
    """


class InvalidPriorityError(DecisionEngineError):
    """
    Prioridade inválida.
    """


class InvalidActionError(DecisionEngineError):
    """
    Ação inválida.
    """


class InvalidDecisionError(DecisionEngineError):
    """
    Decision inválida.
    """


class InvalidDecisionResultError(DecisionEngineError):
    """
    DecisionResult inválido.
    """


class InvalidDecisionConfigurationError(DecisionEngineError):
    """
    Configuração inválida do Decision Engine.
    """


class InvalidConfidenceError(DecisionEngineError):
    """
    Valor de confiança inválido.
    """


class InvalidActionPlanError(DecisionEngineError):
    """
    ActionPlan inválido.
    """


class ValidationError(DecisionEngineError):
    """
    Erro de validação.
    """

