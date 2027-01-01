"""
Audio Copilot
Knowledge Engine

Validation Result

Representa o resultado completo de uma validação da Biblioteca Oficial.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from knowledge_engine.validators.validation_error import ValidationError


@dataclass(slots=True)
class ValidationResult:
    """
    Resultado de uma validação.

    Armazena todos os erros encontrados durante o processo de
    validação e disponibiliza propriedades auxiliares para consulta.
    """

    errors: list[ValidationError] = field(default_factory=list)

    @property
    def is_valid(self) -> bool:
        """
        Indica se a validação foi concluída sem erros.
        """
        return len(self.errors) == 0

    @property
    def error_count(self) -> int:
        """
        Retorna a quantidade de erros encontrados.
        """
        return len(self.errors)

    def add(self, error: ValidationError) -> None:
        """
        Adiciona um erro ao resultado.

        Parameters
        ----------
        error:
            Erro de validação.
        """
        self.errors.append(error)

    def extend(self, errors: list[ValidationError]) -> None:
        """
        Adiciona vários erros ao resultado.

        Parameters
        ----------
        errors:
            Lista de erros.
        """
        self.errors.extend(errors)

    def clear(self) -> None:
        """
        Remove todos os erros.
        """
        self.errors.clear()

    def to_dict(self) -> dict[str, object]:
        """
        Converte o resultado para um dicionário.

        Returns
        -------
        dict
            Resultado serializável.
        """
        return {
            "is_valid": self.is_valid,
            "error_count": self.error_count,
            "errors": [
                error.to_dict()
                for error in self.errors
            ],
        }

    def __len__(self) -> int:
        """
        Retorna a quantidade de erros.
        """
        return self.error_count

    def __bool__(self) -> bool:
        """
        Permite utilizar o objeto em estruturas condicionais.

        True  -> sem erros
        False -> existem erros
        """
        return self.is_valid

    def __iter__(self):
        """
        Permite iterar diretamente sobre os erros.
        """
        return iter(self.errors)

    def __str__(self) -> str:
        """
        Retorna uma representação textual resumida.
        """
        if self.is_valid:
            return "ValidationResult(valid=True, errors=0)"

        return (
            f"ValidationResult("
            f"valid=False, "
            f"errors={self.error_count})"
        )

