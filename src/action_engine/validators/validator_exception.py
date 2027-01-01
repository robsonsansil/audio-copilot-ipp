"""
Audio Copilot
Action Engine - M2.7 Validators

validator_exception.py

Define as exceções oficiais utilizadas pelo módulo Validators.

Autor: Audio Copilot
"""

from __future__ import annotations


class ValidatorError(Exception):
    """
    Exceção base do módulo Validators.

    Esta exceção deverá ser utilizada para representar qualquer
    falha relacionada ao processo de validação de Actions.

    Nenhuma regra de negócio é implementada nesta classe.
    """

    def __repr__(self) -> str:
        """
        Retorna uma representação textual da exceção.
        """
        return f"{self.__class__.__name__}({self.args!r})"

