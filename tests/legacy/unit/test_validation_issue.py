"""
==========================================================
Audio Copilot 

test_validation_issue.py

Testes do modelo ValidationIssue.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.enums.validation_severity import ValidationSeverity
from ai.models.validation_issue import ValidationIssue


# ==========================================================
# Utilitário
# ==========================================================

def criar_issue() -> ValidationIssue:

    return ValidationIssue(
        validator="GainValidator",
        severity=ValidationSeverity.WARNING,
        problem="Ganho elevado.",
        explanation="O ganho está acima do recomendado.",
        suggestion="Reduza o ganho em aproximadamente 6 dB.",
        channel="CH01",
        parameter="gain",
        value=42,
        expected=36,
    )


# ==========================================================
# Criação
# ==========================================================

def test_create_issue():

    issue = criar_issue()

    assert issue.validator == "GainValidator"
    assert issue.severity == ValidationSeverity.WARNING
    assert issue.problem == "Ganho elevado."
    assert issue.explanation == "O ganho está acima do recomendado."
    assert issue.suggestion == "Reduza o ganho em aproximadamente 6 dB."
    assert issue.channel == "CH01"
    assert issue.parameter == "gain"
    assert issue.value == 42
    assert issue.expected == 36


# ==========================================================
# Propriedades
# ==========================================================

def test_has_channel_true():

    issue = criar_issue()

    assert issue.has_channel


def test_has_channel_false():

    issue = criar_issue()

    issue.channel = None

    assert not issue.has_channel


def test_has_parameter_true():

    issue = criar_issue()

    assert issue.has_parameter


def test_has_parameter_false():

    issue = criar_issue()

    issue.parameter = None

    assert not issue.has_parameter


# ==========================================================
# Conversão
# ==========================================================

def test_to_dict():

    issue = criar_issue()

    data = issue.to_dict()

    assert data["validator"] == "GainValidator"
    assert data["severity"] == ValidationSeverity.WARNING.value
    assert data["problem"] == "Ganho elevado."
    assert data["explanation"] == "O ganho está acima do recomendado."
    assert data["suggestion"] == "Reduza o ganho em aproximadamente 6 dB."
    assert data["channel"] == "CH01"
    assert data["parameter"] == "gain"
    assert data["value"] == 42
    assert data["expected"] == 36


# ==========================================================
# Representação textual
# ==========================================================

def test_str_complete():

    issue = criar_issue()

    texto = str(issue)

    assert ValidationSeverity.WARNING.label in texto
    assert "Ganho elevado." in texto
    assert "CH01" in texto
    assert "gain" in texto


def test_str_without_channel():

    issue = criar_issue()

    issue.channel = None

    texto = str(issue)

    assert "Canal:" not in texto
    assert "gain" in texto


def test_str_without_parameter():

    issue = criar_issue()

    issue.parameter = None

    texto = str(issue)

    assert "CH01" in texto
    assert "[gain]" not in texto


def test_str_minimal():

    issue = ValidationIssue(
        validator="GainValidator",
        severity=ValidationSeverity.INFO,
        problem="Tudo correto.",
        explanation="Nenhum problema encontrado.",
        suggestion="Nenhuma ação necessária.",
    )

    texto = str(issue)

    assert ValidationSeverity.INFO.label in texto
    assert "Tudo correto." in texto
    assert "Canal:" not in texto
    assert "[" not in texto.split("Tudo correto.")[-1]



