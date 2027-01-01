"""
exceptions.py

Exceções oficiais do Learning Engine.

Este módulo concentra todas as exceções utilizadas pelo Learning
Engine, permitindo tratamento consistente de erros e mantendo o módulo
independente das demais camadas da plataforma.
"""

from __future__ import annotations


class LearningEngineError(Exception):
    """
    Exceção base do Learning Engine.
    """


class InvalidLearningRecordError(LearningEngineError):
    """
    Registro de aprendizagem inválido.
    """


class InvalidLearningEngineError(LearningEngineError):
    """
    Learning Engine inválido ou inconsistente.
    """

