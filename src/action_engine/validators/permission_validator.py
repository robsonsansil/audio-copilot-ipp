"""
Audio Copilot IPP

M2.7 — Permission Validator

Responsável por validar se uma Action possui permissão
para ser executada.

Este Validator não autentica usuários e não altera a Action.
Sua única responsabilidade é verificar permissões previamente
informadas.

Autor: Audio Copilot
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any

from .validation_result import ValidationResult
from .validator import Validator


class PermissionValidator(Validator):
    """
    Validator responsável por validar permissões de execução.

    Exemplos:

    - operador autorizado;
    - perfil permitido;
    - modo administrador.

    Não autentica usuários.

    Apenas verifica se a permissão informada é válida.
    """

    def __init__(
        self,
        allowed_permissions: Iterable[str] | None = None,
    ) -> None:
        """
        Inicializa o Validator.

        Parameters
        ----------
        allowed_permissions:
            Coleção contendo as permissões aceitas.
        """
        self._allowed_permissions = set(allowed_permissions or [])

    def supports(self, action: Any) -> bool:
        """
        Este Validator suporta qualquer Action.
        """
        return True

    def validate(self, action: Any) -> ValidationResult:
        """
        Valida a permissão da Action.

        Espera que a Action possua o atributo
        'permission'.

        Caso nenhuma permissão tenha sido configurada,
        toda Action será considerada válida.
        """
        if not self._allowed_permissions:
            return ValidationResult(
                success=True,
                message="Validation succeeded.",
                validator=self.__class__.__name__,
            )

        permission = getattr(action, "permission", None)

        if permission in self._allowed_permissions:
            return ValidationResult(
                success=True,
                message="Validation succeeded.",
                validator=self.__class__.__name__,
            )

        return ValidationResult(
            success=False,
            message=f"Permission '{permission}' is not allowed.",
            validator=self.__class__.__name__,
        )

    def __repr__(self) -> str:
        """
        Representação textual do Validator.
        """
        return (
            f"{self.__class__.__name__}"
            f"(allowed_permissions={len(self._allowed_permissions)})"
        )