"""
==========================================================
Audio Copilot 

test_gate_validator.py

Testes do GateValidator.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.enums.validation_severity import ValidationSeverity
from ai.models.channel_config import ChannelConfig
from ai.validators.gate_validator import GateValidator


# ==========================================================
# Utilitário
# ==========================================================


def criar_validator() -> GateValidator:
    """
    Cria uma instância do validador.
    """

    return GateValidator()


def criar_channel() -> ChannelConfig:
    """
    Cria um canal padrão para os testes.
    """

    return ChannelConfig(
        number=1,
        name="Canal 1",
    )


# ==========================================================
# Testes básicos
# ==========================================================


def test_validator_name():

    validator = criar_validator()

    assert validator.name == "GateValidator"


def test_validate_returns_list():

    validator = criar_validator()

    channel = criar_channel()

    resultado = validator.validate(channel)

    assert isinstance(resultado, list)


# ==========================================================
# Canal desabilitado
# ==========================================================


def test_disabled_channel_returns_empty_list():

    validator = criar_validator()

    channel = criar_channel()
    channel.enabled = False

    resultado = validator.validate(channel)

    assert resultado == []


# ==========================================================
# Gate desligado
# ==========================================================


def test_gate_disabled_generates_no_issues():

    validator = criar_validator()

    channel = criar_channel()
    channel.gate.enabled = False

    resultado = validator.validate(channel)

    assert resultado == []


# ==========================================================
# Gate ligado
# ==========================================================


def test_gate_enabled_generates_information():

    validator = criar_validator()

    channel = criar_channel()
    channel.gate.enabled = True

    resultado = validator.validate(channel)

    assert len(resultado) >= 1

    issue = resultado[0]

    assert issue.severity == ValidationSeverity.INFO
    assert issue.parameter == "Gate"
    assert issue.problem == "Gate habilitado."


# ==========================================================
# Threshold
# ==========================================================


def test_high_threshold_generates_warning():

    validator = criar_validator()

    channel = criar_channel()
    channel.gate.enabled = True
    channel.gate.threshold = -10.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Threshold muito alto."
        for issue in resultado
    )


# ==========================================================
# Attack
# ==========================================================


def test_slow_attack_generates_warning():

    validator = criar_validator()

    channel = criar_channel()
    channel.gate.enabled = True
    channel.gate.attack = 30.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Attack muito lento."
        for issue in resultado
    )


# ==========================================================
# Hold
# ==========================================================


def test_short_hold_generates_info():

    validator = criar_validator()

    channel = criar_channel()
    channel.gate.enabled = True
    channel.gate.hold = 10.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Hold muito curto."
        for issue in resultado
    )


# ==========================================================
# Release
# ==========================================================


def test_short_release_generates_warning():

    validator = criar_validator()

    channel = criar_channel()
    channel.gate.enabled = True
    channel.gate.release = 20.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Release muito curto."
        for issue in resultado
    )


# ==========================================================
# Depth
# ==========================================================


def test_high_depth_generates_info():

    validator = criar_validator()

    channel = criar_channel()
    channel.gate.enabled = True
    channel.gate.depth = -80.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Depth muito elevada."
        for issue in resultado
    )


# ==========================================================
# Configuração saudável
# ==========================================================


def test_recommended_gate_configuration():

    validator = criar_validator()

    channel = criar_channel()

    channel.gate.enabled = True
    channel.gate.threshold = -40.0
    channel.gate.attack = 10.0
    channel.gate.hold = 100.0
    channel.gate.release = 150.0
    channel.gate.depth = -40.0

    resultado = validator.validate(channel)

    problemas = [
        issue.problem
        for issue in resultado
    ]

    assert "Threshold muito alto." not in problemas
    assert "Attack muito lento." not in problemas
    assert "Hold muito curto." not in problemas
    assert "Release muito curto." not in problemas
    assert "Depth muito elevada." not in problemas



