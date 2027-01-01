"""
Audio Copilot
Knowledge Engine

Duplicate Validator

Valida duplicidades dentro da Biblioteca Oficial.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from knowledge_engine.validators.base_validator import BaseValidator
from knowledge_engine.validators.validation_error import ValidationError
from knowledge_engine.validators.validation_result import ValidationResult


class DuplicateValidator(BaseValidator):
    """
    Validador responsável por detectar registros duplicados.

    A comparação é realizada utilizando um ou mais campos
    considerados chave (ex.: id, brand+model, alias etc.).

    Responsabilidades
    -----------------
    - detectar registros duplicados
    - suportar chave simples
    - suportar chave composta
    - ignorar diferenças entre maiúsculas/minúsculas
    - ignorar espaços nas extremidades

    Não verifica

    - schema
    - tipos
    - UUID
    - referências
    - consistência
    """

    def __init__(
        self,
        key_fields: list[str],
    ) -> None:
        super().__init__()

        if not key_fields:
            raise ValueError(
                "É necessário informar ao menos um campo para comparação."
            )

        self._key_fields = key_fields

    @property
    def key_fields(self) -> list[str]:
        """
        Campos utilizados para comparação.
        """
        return self._key_fields

    def validate(
        self,
        source: Path | dict[str, Any] | list[dict[str, Any]],
    ) -> ValidationResult:
        """
        Valida duplicidade de registros.

        Parameters
        ----------
        source
            Lista de documentos.

        Returns
        -------
        ValidationResult
        """
        self.reset()

        if isinstance(source, Path):
            raise TypeError(
                "DuplicateValidator aceita apenas objetos carregados em memória."
            )

        if isinstance(source, dict):
            source = [source]

        seen: dict[tuple[Any, ...], int] = {}

        for index, document in enumerate(source):

            key = self._build_key(document)

            if key is None:
                continue

            if key in seen:

                self.result.add(
                    ValidationError(
                        validator=self.name,
                        file=f"[{index}]",
                        field=", ".join(self._key_fields),
                        message=(
                            f"Registro duplicado "
                            f"(primeira ocorrência em [{seen[key]}])."
                        ),
                        value=document,
                    )
                )

            else:
                seen[key] = index

        return self.result

    def _build_key(
        self,
        document: dict[str, Any],
    ) -> tuple[Any, ...] | None:
        """
        Constrói a chave utilizada na comparação.
        """

        values: list[Any] = []

        for field in self._key_fields:

            if field not in document:
                return None

            value = document[field]

            if isinstance(value, str):
                value = value.strip().casefold()

            values.append(value)

        return tuple(values)

