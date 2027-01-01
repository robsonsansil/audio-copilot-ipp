"""
Audio Copilot
Knowledge Engine

Reference Validator

Valida referências entre registros da Biblioteca Oficial.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from knowledge_engine.validators.base_validator import BaseValidator
from knowledge_engine.validators.validation_error import ValidationError
from knowledge_engine.validators.validation_result import ValidationResult


class ReferenceValidator(BaseValidator):
    """
    Validador responsável pelas referências entre registros.

    Responsabilidades
    -----------------
    - verificar existência de referências
    - validar listas de referências
    - detectar referências inválidas
    - detectar autorreferências

    Não verifica

    - schema
    - tipos
    - UUID
    - duplicidades
    - consistência
    """

    def __init__(
        self,
        id_field: str = "id",
        reference_field: str = "references",
    ) -> None:
        super().__init__()

        self._id_field = id_field
        self._reference_field = reference_field

    @property
    def id_field(self) -> str:
        return self._id_field

    @property
    def reference_field(self) -> str:
        return self._reference_field

    def validate(
        self,
        source: Path | dict[str, Any] | list[dict[str, Any]],
    ) -> ValidationResult:
        """
        Valida referências entre registros.
        """
        self.reset()

        if isinstance(source, Path):
            raise TypeError(
                "ReferenceValidator aceita apenas objetos carregados em memória."
            )

        if isinstance(source, dict):
            source = [source]

        ids: set[str] = set()

        for document in source:

            identifier = document.get(self._id_field)

            if isinstance(identifier, str):
                ids.add(identifier)

        for index, document in enumerate(source):

            self._validate_document(
                document=document,
                valid_ids=ids,
                location=f"[{index}]",
            )

        return self.result

    def _validate_document(
        self,
        document: dict[str, Any],
        valid_ids: set[str],
        location: str,
    ) -> None:
        """
        Valida um único documento.
        """

        identifier = document.get(self._id_field)

        references = document.get(self._reference_field)

        if references is None:
            return

        if not isinstance(references, list):

            self.result.add(
                ValidationError(
                    validator=self.name,
                    file=location,
                    field=self._reference_field,
                    message="References deve ser uma lista.",
                    value=references,
                )
            )
            return

        for index, reference in enumerate(references):

            if not isinstance(reference, str):

                self.result.add(
                    ValidationError(
                        validator=self.name,
                        file=location,
                        field=f"{self._reference_field}[{index}]",
                        message="Cada referência deve ser uma string.",
                        value=reference,
                    )
                )
                continue

            if identifier == reference:

                self.result.add(
                    ValidationError(
                        validator=self.name,
                        file=location,
                        field=f"{self._reference_field}[{index}]",
                        message="Autorreferência não é permitida.",
                        value=reference,
                    )
                )
                continue

            if reference not in valid_ids:

                self.result.add(
                    ValidationError(
                        validator=self.name,
                        file=location,
                        field=f"{self._reference_field}[{index}]",
                        message="Referência inexistente.",
                        value=reference,
                    )
                )

