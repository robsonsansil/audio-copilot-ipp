"""
Testes da classe RequiredFieldsValidator.
"""

from __future__ import annotations

import pytest

from knowledge_engine.validators.required_fields_validator import (
    RequiredFieldsValidator,
)


def _validator() -> RequiredFieldsValidator:
    """
    Cria um validador padrão para os testes.
    """
    return RequiredFieldsValidator(
        [
            "id",
            "brand",
            "model",
        ]
    )


def test_constructor() -> None:
    """
    Deve armazenar corretamente os campos obrigatórios.
    """
    validator = _validator()

    assert validator.required_fields == [
        "id",
        "brand",
        "model",
    ]


def test_validate_valid_document() -> None:
    """
    Deve validar corretamente um documento válido.
    """
    validator = _validator()

    result = validator.validate(
        {
            "id": "001",
            "brand": "Shure",
            "model": "SM58",
        }
    )

    assert result.is_valid
    assert result.error_count == 0


def test_validate_missing_one_field() -> None:
    """
    Deve detectar um campo obrigatório ausente.
    """
    validator = _validator()

    result = validator.validate(
        {
            "id": "001",
            "brand": "Shure",
        }
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.field == "model"
    assert error.validator == "RequiredFieldsValidator"


def test_validate_missing_multiple_fields() -> None:
    """
    Deve detectar vários campos obrigatórios ausentes.
    """
    validator = _validator()

    result = validator.validate(
        {
            "brand": "Shure",
        }
    )

    assert not result.is_valid
    assert result.error_count == 2

    fields = sorted(error.field for error in result)

    assert fields == [
        "id",
        "model",
    ]


def test_validate_list_of_documents() -> None:
    """
    Deve validar corretamente uma lista de documentos.
    """
    validator = _validator()

    result = validator.validate(
        [
            {
                "id": "001",
                "brand": "Shure",
                "model": "SM58",
            },
            {
                "id": "002",
                "brand": "AKG",
            },
        ]
    )

    assert not result.is_valid
    assert result.error_count == 1

    assert result.errors[0].field == "model"
    assert result.errors[0].file == "[1]"


def test_validate_empty_document() -> None:
    """
    Deve informar todos os campos obrigatórios ausentes.
    """
    validator = _validator()

    result = validator.validate({})

    assert result.error_count == 3

    fields = sorted(error.field for error in result)

    assert fields == [
        "brand",
        "id",
        "model",
    ]


def test_validate_empty_list() -> None:
    """
    Uma lista vazia deve ser considerada válida.
    """
    validator = _validator()

    result = validator.validate([])

    assert result.is_valid
    assert result.error_count == 0


def test_validate_path_raises_type_error(tmp_path) -> None:
    """
    Não deve aceitar objetos Path.
    """
    validator = _validator()

    with pytest.raises(TypeError):
        validator.validate(tmp_path / "microphones.json")


def test_multiple_validations_are_independent() -> None:
    """
    Cada validação deve reiniciar o ValidationResult.
    """
    validator = _validator()

    result1 = validator.validate(
        {
            "brand": "Shure",
        }
    )

    assert result1.error_count == 2

    result2 = validator.validate(
        {
            "id": "001",
            "brand": "Shure",
            "model": "SM58",
        }
    )

    assert result2.is_valid
    assert result2.error_count == 0


