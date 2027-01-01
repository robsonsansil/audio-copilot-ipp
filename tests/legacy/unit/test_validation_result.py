"""
==========================================================
Audio Copilot 

test_validation_result.py

Testes do modelo ValidationResult.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.enums.validation_severity import ValidationSeverity
from ai.models.validation_issue import ValidationIssue
from ai.models.validation_result import ValidationResult


# ==========================================================
# Utilitário
# ==========================================================

def criar_issue(
    severity: ValidationSeverity,
    validator: str = "GainValidator",
) -> ValidationIssue:

    return ValidationIssue(
        validator=validator,
        severity=severity,
        problem="Problema",
        explanation="Explicação",
        suggestion="Sugestão",
        channel="CH01",
        parameter="gain",
        value=40,
        expected=30,
    )


# ==========================================================
# Criação
# ==========================================================

def test_create_result():

    result = ValidationResult()

    assert result.total == 0
    assert result.is_valid
    assert not result.has_issues
    assert len(result) == 0


# ==========================================================
# Manipulação
# ==========================================================

def test_add_issue():

    result = ValidationResult()

    result.add(
        criar_issue(
            ValidationSeverity.WARNING
        )
    )

    assert result.total == 1
    assert result.has_issues
    assert not result.is_valid


def test_extend():

    result = ValidationResult()

    result.extend(
        [
            criar_issue(
                ValidationSeverity.INFO
            ),
            criar_issue(
                ValidationSeverity.ERROR
            ),
        ]
    )

    assert result.total == 2


def test_clear():

    result = ValidationResult()

    result.add(
        criar_issue(
            ValidationSeverity.WARNING
        )
    )

    assert result.total == 1

    result.clear()

    assert result.total == 0
    assert result.is_valid


# ==========================================================
# Severidade
# ==========================================================

def test_highest_severity():

    result = ValidationResult()

    result.extend(
        [
            criar_issue(
                ValidationSeverity.INFO
            ),
            criar_issue(
                ValidationSeverity.WARNING
            ),
            criar_issue(
                ValidationSeverity.ERROR
            ),
        ]
    )

    assert (
        result.severity
        == ValidationSeverity.ERROR
    )


def test_highest_severity_critical():

    result = ValidationResult()

    result.extend(
        [
            criar_issue(
                ValidationSeverity.INFO
            ),
            criar_issue(
                ValidationSeverity.CRITICAL
            ),
        ]
    )

    assert (
        result.severity
        == ValidationSeverity.CRITICAL
    )


# ==========================================================
# Consultas
# ==========================================================

def test_by_severity():

    result = ValidationResult()

    result.extend(
        [
            criar_issue(
                ValidationSeverity.INFO
            ),
            criar_issue(
                ValidationSeverity.WARNING
            ),
            criar_issue(
                ValidationSeverity.WARNING
            ),
        ]
    )

    issues = result.by_severity(
        ValidationSeverity.WARNING
    )

    assert len(issues) == 2


def test_by_validator():

    result = ValidationResult()

    result.extend(
        [
            criar_issue(
                ValidationSeverity.INFO,
                "GainValidator",
            ),
            criar_issue(
                ValidationSeverity.WARNING,
                "GateValidator",
            ),
            criar_issue(
                ValidationSeverity.ERROR,
                "GateValidator",
            ),
        ]
    )

    issues = result.by_validator(
        "GateValidator"
    )

    assert len(issues) == 2


# ==========================================================
# Estatísticas
# ==========================================================

def test_statistics():

    result = ValidationResult()

    result.extend(
        [
            criar_issue(
                ValidationSeverity.INFO
            ),
            criar_issue(
                ValidationSeverity.WARNING
            ),
            criar_issue(
                ValidationSeverity.WARNING
            ),
            criar_issue(
                ValidationSeverity.ERROR
            ),
            criar_issue(
                ValidationSeverity.CRITICAL
            ),
        ]
    )

    assert result.info_count == 1
    assert result.warning_count == 2
    assert result.error_count == 1
    assert result.critical_count == 1


# ==========================================================
# Exportação
# ==========================================================

def test_to_dict():

    result = ValidationResult()

    result.add(
        criar_issue(
            ValidationSeverity.WARNING
        )
    )

    data = result.to_dict()

    assert data["valid"] is False
    assert data["severity"] == ValidationSeverity.WARNING.value
    assert data["total"] == 1
    assert data["info"] == 0
    assert data["warnings"] == 1
    assert data["errors"] == 0
    assert data["critical"] == 0
    assert len(data["issues"]) == 1


# ==========================================================
# Recursos do Python
# ==========================================================

def test_len():

    result = ValidationResult()

    result.extend(
        [
            criar_issue(
                ValidationSeverity.INFO
            ),
            criar_issue(
                ValidationSeverity.ERROR
            ),
        ]
    )

    assert len(result) == 2


def test_iter():

    result = ValidationResult()

    result.extend(
        [
            criar_issue(
                ValidationSeverity.INFO
            ),
            criar_issue(
                ValidationSeverity.WARNING
            ),
        ]
    )

    issues = list(result)

    assert len(issues) == 2
    assert isinstance(
        issues[0],
        ValidationIssue,
    )



