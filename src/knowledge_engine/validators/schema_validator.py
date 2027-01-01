"""
Audio Copilot
Knowledge Engine

Schema Validator

Valida documentos JSON utilizando os Schemas Oficiais da Biblioteca.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from jsonschema import ValidationError as JsonSchemaValidationError
from jsonschema import validate

from knowledge_engine.validators.base_validator import BaseValidator
from knowledge_engine.validators.validation_error import ValidationError
from knowledge_engine.validators.validation_result import ValidationResult


class SchemaValidator(BaseValidator):
    """
    Validador baseado em JSON Schema.

    Responsabilidades
    -----------------
    - validar sintaxe do JSON
    - validar estrutura
    - validar campos obrigatórios
    - validar tipos
    - validar enums
    - validar limites definidos no schema

    Não realiza:

    - validação de UUID
    - validação de aliases
    - validação de duplicidade
    - validação de referências
    """

    def __init__(self, schema: dict[str, Any]) -> None:
        super().__init__()
        self._schema = schema

    @property
    def schema(self) -> dict[str, Any]:
        """
        Retorna o schema utilizado.
        """
        return self._schema

    @classmethod
    def from_file(cls, schema_file: Path | str) -> "SchemaValidator":
        """
        Cria um validador carregando o schema a partir de um arquivo.

        Parameters
        ----------
        schema_file:
            Caminho do arquivo JSON Schema.

        Returns
        -------
        SchemaValidator
        """
        schema_path = Path(schema_file)

        with schema_path.open(
            "r",
            encoding="utf-8",
        ) as file:
            schema = json.load(file)

        return cls(schema)

    def validate(
        self,
        source: Path | dict[str, Any] | list[dict[str, Any]],
    ) -> ValidationResult:
        """
        Valida um documento utilizando o JSON Schema.

        Parameters
        ----------
        source:
            Caminho para um JSON ou objeto já carregado.

        Returns
        -------
        ValidationResult
        """
        self.reset()

        if isinstance(source, Path):
            with source.open(
                "r",
                encoding="utf-8",
            ) as file:
                data = json.load(file)
            filename = source.name

        else:
            data = source
            filename = "<memory>"

        try:
            validate(
                instance=data,
                schema=self._schema,
            )

        except JsonSchemaValidationError as exc:
            self.result.add(
                ValidationError(
                    validator=self.name,
                    file=filename,
                    field=".".join(
                        str(item)
                        for item in exc.absolute_path
                    ),
                    message=exc.message,
                    value=exc.instance,
                )
            )

        return self.result

