"""
Testes da classe TypeValidator.
"""

from __future__ import annotations

import pytest

from knowledge_engine.validators.type_validator import TypeValidator


def _validator() -> TypeValidator:
    """
    Cria um validador padrão para os testes.
    """
    return TypeValidator(
        {
            "brand": str,
            "model": str,
            "phantom": bool,
            "channels": int,
            "specs": dict,
            "tags": list,
        }
    )


def test_constructor() -> None:
    """
    Deve armazenar corretamente o mapa de tipos.
    """
    validator = _validator()

    assert validator.field_types["brand"] is str
    assert validator.field_types["channels"] is int
    assert validator.field_types["phantom"] is bool


def test_validate_valid_document() -> None:
    """
    Deve validar corretamente um documento válido.
    """
    validator = _validator()

    result = validator.validate(
        {
            "brand": "Soundcraft",
            "model": "Ui24R",
            "phantom": True,
            "channels": 24,
            "specs": {},
            "tags": [],
        }
    )

    assert result.is_valid
    assert result.error_count == 0


def test_validate_invalid_string_type() -> None:
    """
    Deve detectar tipo inválido em campo string.
    """
    validator = _validator()

    result = validator.validate(
        {
            "brand": 123,
            "model": "Ui24R",
        }
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.field == "brand"
    assert error.validator == "TypeValidator"


def test_validate_invalid_integer_type() -> None:
    """
    Deve detectar tipo inválido em campo inteiro.
    """
    validator = _validator()

    result = validator.validate(
        {
            "channels": "24",
        }
    )

    assert not result.is_valid
    assert result.error_count == 1


def test_validate_invalid_boolean_type() -> None:
    """
    Deve detectar tipo inválido em campo booleano.
    """
    validator = _validator()

    result = validator.validate(
        {
            "phantom": "true",
        }
    )

    assert not result.is_valid
    assert result.error_count == 1


def test_validate_invalid_dict_type() -> None:
    """
    Deve detectar tipo inválido em campo dict.
    """
    validator = _validator()

    result = validator.validate(
        {
            "specs": [],
        }
    )

    assert not result.is_valid
    assert result.error_count == 1


def test_validate_invalid_list_type() -> None:
    """
    Deve detectar tipo inválido em campo list.
    """
    validator = _validator()

    result = validator.validate(
        {
            "tags": {},
        }
    )

    assert not result.is_valid
    assert result.error_count == 1


def test_validate_multiple_errors() -> None:
    """
    Deve registrar todos os erros encontrados.
    """
    validator = _validator()

    result = validator.validate(
        {
            "brand": 123,
            "channels": "24",
            "phantom": "yes",
            "tags": {},
        }
    )

    assert not result.is_valid
    assert result.error_count == 4


def test_validate_ignores_missing_fields() -> None:
    """
    Campos ausentes não devem gerar erro.
    """
    validator = _validator()

    result = validator.validate(
        {
            "brand": "Shure",
        }
    )

    assert result.is_valid
    assert result.error_count == 0


def test_validate_list_of_documents() -> None:
    """
    Deve validar corretamente uma lista de documentos.
    """
    validator = _validator()

    result = validator.validate(
        [
            {
                "brand": "Shure",
                "channels": 2,
            },
            {
                "brand": 123,
                "channels": "24",
            },
        ]
    )

    assert not result.is_valid
    assert result.error_count == 2

    assert result.errors[0].file == "[1]"


def test_validate_empty_document() -> None:
    """
    Documento vazio deve ser considerado válido.
    """
    validator = _validator()

    result = validator.validate({})

    assert result.is_valid
    assert result.error_count == 0


def test_validate_empty_list() -> None:
    """
    Lista vazia deve ser considerada válida.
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
            "brand": 123,
        }
    )

    assert result1.error_count == 1

    result2 = validator.validate(
        {
            "brand": "Shure",
        }
    )

    assert result2.is_valid
    assert result2.error_count == 0


