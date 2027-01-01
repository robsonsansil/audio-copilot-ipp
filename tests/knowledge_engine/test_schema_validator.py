"""
Testes da classe SchemaValidator.
"""

from __future__ import annotations

import json

from knowledge_engine.validators.schema_validator import SchemaValidator


def _schema() -> dict:
    """
    Schema simples utilizado nos testes.
    """
    return {
        "type": "object",
        "required": [
            "brand",
            "model",
        ],
        "properties": {
            "brand": {
                "type": "string",
            },
            "model": {
                "type": "string",
            },
            "channels": {
                "type": "integer",
            },
        },
        "additionalProperties": False,
    }


def test_constructor() -> None:
    """
    Deve armazenar corretamente o schema informado.
    """
    schema = _schema()

    validator = SchemaValidator(schema)

    assert validator.schema == schema


def test_validate_valid_object() -> None:
    """
    Deve validar corretamente um objeto válido.
    """
    validator = SchemaValidator(_schema())

    result = validator.validate(
        {
            "brand": "Soundcraft",
            "model": "Ui24R",
            "channels": 24,
        }
    )

    assert result.is_valid
    assert result.error_count == 0


def test_validate_missing_required_field() -> None:
    """
    Deve detectar ausência de campo obrigatório.
    """
    validator = SchemaValidator(_schema())

    result = validator.validate(
        {
            "brand": "Soundcraft",
        }
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.validator == "SchemaValidator"
    assert error.file == "<memory>"


def test_validate_invalid_type() -> None:
    """
    Deve detectar tipo inválido.
    """
    validator = SchemaValidator(_schema())

    result = validator.validate(
        {
            "brand": "Soundcraft",
            "model": "Ui24R",
            "channels": "24",
        }
    )

    assert not result.is_valid
    assert result.error_count == 1


def test_validate_unknown_property() -> None:
    """
    Deve detectar propriedades não permitidas.
    """
    validator = SchemaValidator(_schema())

    result = validator.validate(
        {
            "brand": "Soundcraft",
            "model": "Ui24R",
            "version": "3.0",
        }
    )

    assert not result.is_valid
    assert result.error_count == 1


def test_validate_json_file(tmp_path) -> None:
    """
    Deve validar corretamente um arquivo JSON.
    """
    file = tmp_path / "console.json"

    file.write_text(
        json.dumps(
            {
                "brand": "Soundcraft",
                "model": "Ui24R",
                "channels": 24,
            }
        ),
        encoding="utf-8",
    )

    validator = SchemaValidator(_schema())

    result = validator.validate(file)

    assert result.is_valid


def test_load_schema_from_file(tmp_path) -> None:
    """
    Deve carregar o schema a partir de um arquivo.
    """
    schema_file = tmp_path / "schema.json"

    schema_file.write_text(
        json.dumps(_schema()),
        encoding="utf-8",
    )

    validator = SchemaValidator.from_file(schema_file)

    assert validator.schema["type"] == "object"
    assert "brand" in validator.schema["properties"]


def test_multiple_validations_are_independent() -> None:
    """
    Cada validação deve reiniciar o ValidationResult.
    """
    validator = SchemaValidator(_schema())

    result1 = validator.validate(
        {
            "brand": "Soundcraft",
        }
    )

    assert result1.error_count == 1

    result2 = validator.validate(
        {
            "brand": "Soundcraft",
            "model": "Ui24R",
            "channels": 24,
        }
    )

    assert result2.is_valid
    assert result2.error_count == 0


