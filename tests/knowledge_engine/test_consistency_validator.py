"""
Testes da classe ConsistencyValidator.
"""

from __future__ import annotations

import pytest

from knowledge_engine.validators.consistency_validator import (
    ConsistencyValidator,
)


def _validator() -> ConsistencyValidator:
    """
    Cria um ConsistencyValidator.
    """
    return ConsistencyValidator()


# ------------------------------------------------------------------
# Construtor
# ------------------------------------------------------------------


def test_validator_creation() -> None:
    """
    Deve criar corretamente o validator.
    """
    validator = _validator()

    assert validator.name == "ConsistencyValidator"


# ------------------------------------------------------------------
# Documento válido
# ------------------------------------------------------------------


def test_valid_document() -> None:
    """
    Documento consistente deve ser considerado válido.
    """
    validator = _validator()

    result = validator.validate(
        {
            "specs": {
                "frequency_min_hz": 20,
                "frequency_max_hz": 20000,
                "power_w": 500,
                "transducer": "dynamic",
                "phantom_power": False,
                "category": "active",
                "active": True,
            }
        }
    )

    assert result.is_valid
    assert result.error_count == 0


# ------------------------------------------------------------------
# Frequência
# ------------------------------------------------------------------


def test_invalid_frequency_range() -> None:
    """
    Frequência mínima não pode ser maior que a máxima.
    """
    validator = _validator()

    result = validator.validate(
        {
            "specs": {
                "frequency_min_hz": 20000,
                "frequency_max_hz": 20,
            }
        }
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.field == "specs.frequency_min_hz"
    assert (
        error.message
        == "A frequência mínima não pode ser maior que a frequência máxima."
    )


# ------------------------------------------------------------------
# Potência
# ------------------------------------------------------------------


def test_negative_power() -> None:
    """
    Potência negativa deve gerar erro.
    """
    validator = _validator()

    result = validator.validate(
        {
            "specs": {
                "power_w": -500,
            }
        }
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.field == "specs.power_w"
    assert error.message == "A potência não pode ser negativa."


# ------------------------------------------------------------------
# Phantom
# ------------------------------------------------------------------


def test_dynamic_microphone_using_phantom() -> None:
    """
    Microfone dinâmico utilizando phantom deve gerar erro.
    """
    validator = _validator()

    result = validator.validate(
        {
            "specs": {
                "transducer": "dynamic",
                "phantom_power": True,
            }
        }
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.field == "specs.phantom_power"

    assert (
        error.message
        == "Microfones dinâmicos normalmente não utilizam phantom power."
    )


# ------------------------------------------------------------------
# Speaker
# ------------------------------------------------------------------


def test_passive_equipment_marked_as_active() -> None:
    """
    Equipamento passivo não pode ser marcado como ativo.
    """
    validator = _validator()

    result = validator.validate(
        {
            "specs": {
                "category": "passive",
                "active": True,
            }
        }
    )

    assert not result.is_valid
    assert result.error_count == 1

    error = result.errors[0]

    assert error.field == "specs.active"

    assert (
        error.message
        == "Um equipamento passivo não pode ser marcado como ativo."
    )


# ------------------------------------------------------------------
# Múltiplos erros
# ------------------------------------------------------------------


def test_multiple_errors() -> None:
    """
    Deve acumular todos os erros encontrados.
    """
    validator = _validator()

    result = validator.validate(
        {
            "specs": {
                "frequency_min_hz": 20000,
                "frequency_max_hz": 20,
                "power_w": -200,
                "transducer": "dynamic",
                "phantom_power": True,
                "category": "passive",
                "active": True,
            }
        }
    )

    assert not result.is_valid
    assert result.error_count == 4


# ------------------------------------------------------------------
# Lista de documentos
# ------------------------------------------------------------------


def test_validate_multiple_documents() -> None:
    """
    Deve validar listas de documentos.
    """
    validator = _validator()

    result = validator.validate(
        [
            {
                "specs": {
                    "power_w": 100,
                }
            },
            {
                "specs": {
                    "power_w": -100,
                }
            },
        ]
    )

    assert not result.is_valid
    assert result.error_count == 1

    assert result.errors[0].file == "[1]"


# ------------------------------------------------------------------
# Documento vazio
# ------------------------------------------------------------------


def test_empty_document() -> None:
    """
    Documento vazio deve ser considerado válido.
    """
    validator = _validator()

    result = validator.validate({})

    assert result.is_valid
    assert result.error_count == 0


def test_empty_list() -> None:
    """
    Lista vazia deve ser considerada válida.
    """
    validator = _validator()

    result = validator.validate([])

    assert result.is_valid
    assert result.error_count == 0


# ------------------------------------------------------------------
# Path
# ------------------------------------------------------------------


def test_validate_path_raises_type_error(tmp_path) -> None:
    """
    Não deve aceitar objetos Path.
    """
    validator = _validator()

    with pytest.raises(TypeError):
        validator.validate(tmp_path / "microphones.json")


# ------------------------------------------------------------------
# Independência entre validações
# ------------------------------------------------------------------


def test_multiple_validations_are_independent() -> None:
    """
    Cada validação deve iniciar com ValidationResult limpo.
    """
    validator = _validator()

    result1 = validator.validate(
        {
            "specs": {
                "power_w": -10,
            }
        }
    )

    assert result1.error_count == 1

    result2 = validator.validate(
        {
            "specs": {
                "power_w": 100,
            }
        }
    )

    assert result2.is_valid
    assert result2.error_count == 0


