"""
==========================================================
Audio Copilot 

test_compressor_validator.py

Testes do CompressorValidator.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.enums.validation_severity import ValidationSeverity
from ai.models.channel_config import ChannelConfig
from ai.validators.compressor_validator import (
    CompressorValidator,
)


# ==========================================================
# Utilitário
# ==========================================================


def criar_validator() -> CompressorValidator:
    """
    Cria uma instância do validador.
    """

    return CompressorValidator()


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

    assert validator.name == "CompressorValidator"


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
# Compressor desligado
# ==========================================================


def test_compressor_disabled_returns_empty_list():

    validator = criar_validator()

    channel = criar_channel()
    channel.compressor.enabled = False

    resultado = validator.validate(channel)

    assert resultado == []


# ==========================================================
# Ratio
# ==========================================================


def test_high_ratio_generates_warning():

    validator = criar_validator()

    channel = criar_channel()
    channel.compressor.enabled = True
    channel.compressor.ratio = 8.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Ratio muito elevado."
        for issue in resultado
    )


# ==========================================================
# Threshold
# ==========================================================


def test_low_threshold_generates_warning():

    validator = criar_validator()

    channel = criar_channel()
    channel.compressor.enabled = True
    channel.compressor.threshold = -50.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Threshold muito baixo."
        for issue in resultado
    )


# ==========================================================
# Attack
# ==========================================================


def test_slow_attack_generates_info():

    validator = criar_validator()

    channel = criar_channel()
    channel.compressor.enabled = True
    channel.compressor.attack = 80.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Attack muito lento."
        for issue in resultado
    )


# ==========================================================
# Release
# ==========================================================


def test_short_release_generates_warning():

    validator = criar_validator()

    channel = criar_channel()
    channel.compressor.enabled = True
    channel.compressor.release = 20.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Release muito curto."
        for issue in resultado
    )


# ==========================================================
# Makeup Gain
# ==========================================================


def test_high_makeup_gain_generates_warning():

    validator = criar_validator()

    channel = criar_channel()
    channel.compressor.enabled = True
    channel.compressor.makeup_gain = 15.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Makeup Gain excessivo."
        for issue in resultado
    )


# ==========================================================
# Configuração saudável
# ==========================================================


def test_recommended_compressor_configuration():

    validator = criar_validator()

    channel = criar_channel()

    channel.compressor.enabled = True
    channel.compressor.ratio = 3.0
    channel.compressor.threshold = -20.0
    channel.compressor.attack = 10.0
    channel.compressor.release = 120.0
    channel.compressor.makeup_gain = 3.0

    resultado = validator.validate(channel)

    problemas = [
        issue.problem
        for issue in resultado
    ]

    assert "Ratio muito elevado." not in problemas
    assert "Threshold muito baixo." not in problemas
    assert "Attack muito lento." not in problemas
    assert "Release muito curto." not in problemas
    assert "Makeup Gain excessivo." not in problemas


# ==========================================================
# Severidades
# ==========================================================


def test_issue_severities():

    validator = criar_validator()

    channel = criar_channel()

    channel.compressor.enabled = True
    channel.compressor.ratio = 10.0
    channel.compressor.threshold = -50.0
    channel.compressor.attack = 80.0
    channel.compressor.release = 20.0
    channel.compressor.makeup_gain = 15.0

    resultado = validator.validate(channel)

    assert len(resultado) == 5

    severidades = {
        issue.problem: issue.severity
        for issue in resultado
    }

    assert severidades["Ratio muito elevado."] == ValidationSeverity.WARNING
    assert severidades["Threshold muito baixo."] == ValidationSeverity.WARNING
    assert severidades["Attack muito lento."] == ValidationSeverity.INFO
    assert severidades["Release muito curto."] == ValidationSeverity.WARNING
    assert severidades["Makeup Gain excessivo."] == ValidationSeverity.WARNING



