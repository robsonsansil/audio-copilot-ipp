"""
Audio Copilot IPP

M2.7 — Protected Channel Validator

Responsável por impedir alterações em canais protegidos.

Este Validator apenas verifica se o canal da Action
está protegido.

Não altera a proteção do canal e não modifica a Action.

Autor: Audio Copilot
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any

from .validation_result import ValidationResult
from .validator import Validator


class ProtectedChannelValidator(Validator):
    """
    Validator responsável por validar canais protegidos.

    Exemplos:

    - master;
    - retorno técnico;
    - canais bloqueados;
    - canais reservados.

    Não altera a proteção do canal.

    Apenas verifica se a Action pode atuar sobre o canal.
    """

    def __init__(
        self,
        protected_channels: Iterable[int | str] | None = None,
    ) -> None:
        """
        Inicializa o Validator.

        Parameters
        ----------
        protected_channels:
            Coleção contendo os canais protegidos.
        """
        self._protected_channels = set(protected_channels or [])

    def supports(self, action: Any) -> bool:
        """
        Este Validator suporta qualquer Action.
        """
        return True

    def validate(self, action: Any) -> ValidationResult:
        """
        Valida se o canal da Action está protegido.

        Espera que a Action possua o atributo
        'channel'.

        Caso nenhum canal protegido tenha sido
        configurado, toda Action será considerada válida.
        """
        if not self._protected_channels:
            return ValidationResult(
                success=True,
                message="Validation succeeded.",
                validator=self.__class__.__name__,
            )

        channel = getattr(action, "channel", None)

        if channel in self._protected_channels:
            return ValidationResult(
                success=False,
                message=f"Channel '{channel}' is protected.",
                validator=self.__class__.__name__,
            )

        return ValidationResult(
            success=True,
            message="Validation succeeded.",
            validator=self.__class__.__name__,
        )

    def __repr__(self) -> str:
        """
        Representação textual do Validator.
        """
        return (
            f"{self.__class__.__name__}"
            f"(protected_channels={len(self._protected_channels)})"
        )