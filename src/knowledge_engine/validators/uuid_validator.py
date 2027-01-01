"""
Audio Copilot
Knowledge Engine

UUID Validator

Valida os UUIDs utilizados pela Biblioteca Oficial.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any
from uuid import UUID

from knowledge_engine.validators.base_validator import BaseValidator
from knowledge_engine.validators.validation_error import ValidationError
from knowledge_engine.validators.validation_result import ValidationResult


class UUIDValidator(BaseValidator):
    """
    Validador responsável por verificar se os campos definidos
    como UUID possuem formato válido.

    Por padrão valida apenas o campo "id", mas pode receber
    outros campos durante a construção.

    Não verifica:

    - duplicidade
    - schema
    - tipos
    - referências
    - aliases
    """

    def __init__(
        self,
        uuid_fields: list[str] | None = None,
    ) -> None:
        super().__init__()

        self._uuid_fields = uuid_fields or ["id"]

    @property
    def uuid_fields(self) -> list[str]:
        """
        Retorna os campos configurados para validação.
        """
        return self._uuid_fields

    def validate(
        self,
        source: Path | dict[str, Any] | list[dict[str, Any]],
    ) -> ValidationResult:
        """
        Valida os UUIDs presentes no documento.

        Parameters
        ----------
        source
            Documento ou lista de documentos.

        Returns
        -------
        ValidationResult
        """
        self.reset()

        if isinstance(source, Path):
            raise TypeError(
                "UUIDValidator aceita apenas objetos carregados em memória."
            )

        if isinstance(source, list):

            for index, document in enumerate(source):

                self._validate_document(
                    document,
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

        for field in self._uuid_fields:

            if field not in document:
                continue

            value = document[field]

            if not isinstance(value, str):

                self.result.add(
                    ValidationError(
                        validator=self.name,
                        file=location,
                        field=field,
                        message="UUID deve ser uma string.",
                        value=value,
                    )
                )
                continue

            try:
                UUID(value)

            except (ValueError, TypeError):

                self.result.add(
                    ValidationError(
                        validator=self.name,
                        file=location,
                        field=field,
                        message="UUID inválido.",
                        value=value,
                    )
                )

