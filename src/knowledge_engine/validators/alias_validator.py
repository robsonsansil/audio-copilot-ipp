"""
Audio Copilot
Knowledge Engine

Alias Validator

Valida os aliases cadastrados na Biblioteca Oficial.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from knowledge_engine.validators.base_validator import BaseValidator
from knowledge_engine.validators.validation_error import ValidationError
from knowledge_engine.validators.validation_result import ValidationResult


class AliasValidator(BaseValidator):
    """
    Validador responsável pelos aliases.

    Responsabilidades
    -----------------
    - verificar se aliases existem
    - verificar tipo (lista)
    - verificar se todos são strings
    - verificar duplicidade dentro do próprio registro
    - ignorar diferenças entre maiúsculas/minúsculas
    - ignorar espaços nas extremidades

    Não verifica:

    - duplicidade entre registros
    - schema
    - UUID
    - referências
    """

    def __init__(
        self,
        alias_field: str = "aliases",
    ) -> None:
        super().__init__()
        self._alias_field = alias_field

    @property
    def alias_field(self) -> str:
        """
        Campo utilizado para armazenar aliases.
        """
        return self._alias_field

    def validate(
        self,
        source: Path | dict[str, Any] | list[dict[str, Any]],
    ) -> ValidationResult:
        """
        Valida os aliases do documento.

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
                "AliasValidator aceita apenas objetos carregados em memória."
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

        aliases = document.get(self._alias_field)

        if aliases is None:
            return

        if not isinstance(aliases, list):

            self.result.add(
                ValidationError(
                    validator=self.name,
                    file=location,
                    field=self._alias_field,
                    message="Aliases deve ser uma lista.",
                    value=aliases,
                )
            )
            return

        normalized: set[str] = set()

        for index, alias in enumerate(aliases):

            if not isinstance(alias, str):

                self.result.add(
                    ValidationError(
                        validator=self.name,
                        file=location,
                        field=f"{self._alias_field}[{index}]",
                        message="Alias deve ser uma string.",
                        value=alias,
                    )
                )
                continue

            value = alias.strip()

            if value == "":

                self.result.add(
                    ValidationError(
                        validator=self.name,
                        file=location,
                        field=f"{self._alias_field}[{index}]",
                        message="Alias não pode ser vazio.",
                        value=alias,
                    )
                )
                continue

            normalized_value = value.casefold()

            if normalized_value in normalized:

                self.result.add(
                    ValidationError(
                        validator=self.name,
                        file=location,
                        field=f"{self._alias_field}[{index}]",
                        message="Alias duplicado no mesmo registro.",
                        value=alias,
                    )
                )
                continue

            normalized.add(normalized_value)

