"""
Testes da classe ReferenceValidator.
"""

from __future__ import annotations

import pytest

from knowledge_engine.validators.reference_validator import ReferenceValidator


def _validator() -> ReferenceValidator:
    """
    Cria um ReferenceValidator padrão.
    """
    return ReferenceValidator()


def test_constructor_defaults() -> None:
    """
    Deve utilizar os campos padrão.
    """
    validator = _validator()

    assert validator.id_field == "id"
    assert validator.reference_field == "references"


def test_constructor_custom_fields() -> None:
    """
    Deve aceitar nomes de campos personalizados.
    """
    validator = ReferenceValidator(
        id_field="uuid",
        reference_field="related",
    )

    assert validator.id_field == "uuid"
    assert validator.reference_field == "related"


def test_validate_without_references() -> None:
    """
    Documento sem referências deve ser considerado válido.
    """
    validator = _validator()

    result = validator.validate(
        {
            "id": "mic_001",
        }
    )

    assert result.is_valid
    assert result.error_count == 0


def test_validate_valid_references() -> None:
    """
    Todas as referências existem.
    """
    validator = _validator()

    result = validator.validate(
        [
            {
                "id": "mic_001",
                "references": ["mic_002"],
            },
            {
                "id": "mic_002",
            },
        ]
    )

    assert result.is_valid
    assert result.error_count == 0


def test_validate_reference_field_must_be_list() -> None:
    """
    O campo references deve ser uma lista.
    """
    validator = _validator()

    result = validator.validate(
        [
            {
                "id": "mic_001",
                "references": "mic_002",
            },
            {
                "id": "mic_002",
            },
        ]
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.field == "references"
    assert error.message == "References deve ser uma lista."


def test_validate_reference_item_must_be_string() -> None:
    """
    Cada referência deve ser uma string.
    """
    validator = _validator()

    result = validator.validate(
        [
            {
                "id": "mic_001",
                "references": [123],
            },
            {
                "id": "123",
            },
        ]
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.field == "references[0]"
    assert error.message == "Cada referência deve ser uma string."


def test_validate_self_reference() -> None:
    """
    Não deve permitir autorreferência.
    """
    validator = _validator()

    result = validator.validate(
        [
            {
                "id": "mic_001",
                "references": ["mic_001"],
            }
        ]
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.field == "references[0]"
    assert error.message == "Autorreferência não é permitida."


def test_validate_unknown_reference() -> None:
    """
    Deve detectar referências inexistentes.
    """
    validator = _validator()

    result = validator.validate(
        [
            {
                "id": "mic_001",
                "references": ["mic_999"],
            }
        ]
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.field == "references[0]"
    assert error.message == "Referência inexistente."


def test_validate_multiple_invalid_references() -> None:
    """
    Deve registrar todas as referências inválidas.
    """
    validator = _validator()

    result = validator.validate(
        [
            {
                "id": "mic_001",
                "references": [
                    "mic_999",
                    "mic_998",
                ],
            }
        ]
    )

    assert not result.is_valid
    assert result.error_count == 2


def test_validate_multiple_documents() -> None:
    """
    Deve validar corretamente uma lista de documentos.
    """
    validator = _validator()

    result = validator.validate(
        [
            {
                "id": "mic_001",
                "references": ["mic_002"],
            },
            {
                "id": "mic_002",
                "references": ["mic_003"],
            },
            {
                "id": "mic_003",
            },
        ]
    )

    assert result.is_valid
    assert result.error_count == 0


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
        [
            {
                "id": "mic_001",
                "references": ["mic_999"],
            }
        ]
    )

    assert result1.error_count == 1

    result2 = validator.validate(
        [
            {
                "id": "mic_001",
            }
        ]
    )

    assert result2.is_valid
    assert result2.error_count == 0


