"""
Audio Copilot
Knowledge Engine

Required Fields Validator

Valida a presença dos campos obrigatórios de um documento.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from knowledge_engine.validators.base_validator import BaseValidator
from knowledge_engine.validators.validation_error import ValidationError
from knowledge_engine.validators.validation_result import ValidationResult


class RequiredFieldsValidator(BaseValidator):
    """
    Validador responsável por verificar a existência dos campos
    obrigatórios em um documento.

    Não verifica:

    - tipos
    - schema
    - UUID
    - aliases
    - referências
    - consistência
    """

    def __init__(self, required_fields: list[str]) -> None:
        super().__init__()
        self._required_fields = required_fields

    @property
    def required_fields(self) -> list[str]:
        """
        Retorna a lista de campos obrigatórios.
        """
        return self._required_fields

    def validate(
        self,
        source: Path | dict[str, Any] | list[dict[str, Any]],
    ) -> ValidationResult:
        """
        Valida a existência dos campos obrigatórios.

        Parameters
        ----------
        source:
            Documento carregado em memória.

        Returns
        -------
        ValidationResult
        """
        self.reset()

        if isinstance(source, Path):
            raise TypeError(
                "RequiredFieldsValidator aceita apenas objetos carregados em memória."
            )

        if isinstance(source, list):
            for index, item in enumerate(source):
                self._validate_document(
                    item,
                    f"[{index}]",
                )

        else:
            self._validate_document(
                source,
                "<memory>",
            )

        return self.result

    def _validate_document(
        self,
        document: dict[str, Any],
        location: str,
    ) -> None:
        """
        Valida um único documento.
        """
        for field in self._required_fields:

            if field not in document:

                self.result.add(
                    ValidationError(
                        validator=self.name,
                        file=location,
                        field=field,
                        message="Campo obrigatório ausente.",
                    )
                )

