"""
Audio Copilot
Knowledge Engine

Type Validator

Valida os tipos dos campos de um documento.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from knowledge_engine.validators.base_validator import BaseValidator
from knowledge_engine.validators.validation_error import ValidationError
from knowledge_engine.validators.validation_result import ValidationResult


class TypeValidator(BaseValidator):
    """
    Validador responsável por verificar os tipos dos campos.

    Exemplo de mapa de tipos esperado:

    {
        "brand": str,
        "model": str,
        "phantom": bool,
        "channels": int,
        "frequency_response": list,
        "specs": dict,
    }

    Não verifica:

    - schema
    - campos obrigatórios
    - UUID
    - aliases
    - referências
    - duplicidade
    """

    def __init__(
        self,
        field_types: dict[str, type],
    ) -> None:
        super().__init__()
        self._field_types = field_types

    @property
    def field_types(self) -> dict[str, type]:
        """
        Retorna o mapa de tipos esperados.
        """
        return self._field_types

    def validate(
        self,
        source: Path | dict[str, Any] | list[dict[str, Any]],
    ) -> ValidationResult:
        """
        Valida os tipos dos campos.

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
                "TypeValidator aceita apenas objetos carregados em memória."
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

        for field, expected_type in self._field_types.items():

            if field not in document:
                continue

            value = document[field]

            if not isinstance(value, expected_type):

                self.result.add(
                    ValidationError(
                        validator=self.name,
                        file=location,
                        field=field,
                        message=(
                            f"Tipo inválido. "
                            f"Esperado: {expected_type.__name__}. "
                            f"Recebido: {type(value).__name__}."
                        ),
                        value=value,
                    )
                )

