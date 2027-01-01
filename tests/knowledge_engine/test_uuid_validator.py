"""
Testes da classe UUIDValidator.
"""

from __future__ import annotations

import uuid

import pytest

from knowledge_engine.validators.uuid_validator import UUIDValidator


def _validator() -> UUIDValidator:
    """
    Cria um UUIDValidator padrão.
    """
    return UUIDValidator()


def test_constructor_default_field() -> None:
    """
    Deve utilizar o campo 'id' por padrão.
    """
    validator = _validator()

    assert validator.uuid_fields == ["id"]


def test_constructor_custom_fields() -> None:
    """
    Deve aceitar campos personalizados.
    """
    validator = UUIDValidator(
        [
            "microphone_id",
            "manufacturer_id",
        ]
    )

    assert validator.uuid_fields == [
        "microphone_id",
        "manufacturer_id",
    ]


def test_validate_valid_uuid() -> None:
    """
    Deve validar corretamente um UUID válido.
    """
    validator = _validator()

    result = validator.validate(
        {
            "id": str(uuid.uuid4()),
        }
    )

    assert result.is_valid
    assert result.error_count == 0


def test_validate_invalid_uuid() -> None:
    """
    Deve detectar UUID inválido.
    """
    validator = _validator()

    result = validator.validate(
        {
            "id": "abc123",
        }
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.validator == "UUIDValidator"
    assert error.field == "id"
    assert error.message == "UUID inválido."


def test_validate_non_string_uuid() -> None:
    """
    Deve detectar UUID que não seja string.
    """
    validator = _validator()

    result = validator.validate(
        {
            "id": 12345,
        }
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.field == "id"
    assert error.message == "UUID deve ser uma string."


def test_validate_missing_uuid_field() -> None:
    """
    Campos inexistentes não devem gerar erro.
    """
    validator = _validator()

    result = validator.validate(
        {
            "brand": "Shure",
        }
    )

    assert result.is_valid
    assert result.error_count == 0


def test_validate_custom_uuid_fields() -> None:
    """
    Deve validar corretamente campos personalizados.
    """
    validator = UUIDValidator(
        [
            "microphone_id",
            "manufacturer_id",
        ]
    )

    result = validator.validate(
        {
            "microphone_id": str(uuid.uuid4()),
            "manufacturer_id": str(uuid.uuid4()),
        }
    )

    assert result.is_valid
    assert result.error_count == 0


def test_validate_custom_uuid_field_invalid() -> None:
    """
    Deve detectar erro em campo UUID personalizado.
    """
    validator = UUIDValidator(
        [
            "microphone_id",
        ]
    )

    result = validator.validate(
        {
            "microphone_id": "erro",
        }
    )

    assert not result.is_valid
    assert result.error_count == 1

    assert result.errors[0].field == "microphone_id"


def test_validate_multiple_documents() -> None:
    """
    Deve validar corretamente uma lista de documentos.
    """
    validator = _validator()

    result = validator.validate(
        [
            {
                "id": str(uuid.uuid4()),
            },
            {
                "id": "invalido",
            },
        ]
    )

    assert not result.is_valid
    assert result.error_count == 1

    assert result.errors[0].file == "[1]"


def test_validate_multiple_invalid_documents() -> None:
    """
    Deve registrar todos os UUIDs inválidos.
    """
    validator = _validator()

    result = validator.validate(
        [
            {
                "id": "erro1",
            },
            {
                "id": "erro2",
            },
        ]
    )

    assert result.error_count == 2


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
    Cada validação deve iniciar com ValidationResult limpo.
    """
    validator = _validator()

    result1 = validator.validate(
        {
            "id": "erro",
        }
    )

    assert result1.error_count == 1

    result2 = validator.validate(
        {
            "id": str(uuid.uuid4()),
        }
    )

    assert result2.is_valid
    assert result2.error_count == 0


