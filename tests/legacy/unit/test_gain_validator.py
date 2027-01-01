"""
==========================================================
Audio Copilot 

test_gain_validator.py

Testes do GainValidator.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.enums.validation_severity import ValidationSeverity
from ai.models.channel_config import ChannelConfig
from ai.validators.gain_validator import GainValidator


# ==========================================================
# Utilitário
# ==========================================================


def criar_validator() -> GainValidator:
    """
    Cria uma instância do validador.
    """
    return GainValidator()


def criar_channel() -> ChannelConfig:
    """
    Cria um canal padrão para os testes.
    """
    return ChannelConfig(
        number=1,
        name="Vocal",
    )


# ==========================================================
# Testes básicos
# ==========================================================


def test_validator_name():

    validator = criar_validator()

    assert validator.name == "GainValidator"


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
# Clipping
# ==========================================================


def test_detects_clipping():

    validator = criar_validator()

    channel = criar_channel()
    channel.peak = 0.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Canal clipando."
        for issue in resultado
    )

    clipping = next(
        issue
        for issue in resultado
        if issue.problem == "Canal clipando."
    )

    assert clipping.severity == ValidationSeverity.CRITICAL
    assert clipping.parameter == "Peak"


# ==========================================================
# Headroom
# ==========================================================


def test_detects_low_headroom():

    validator = criar_validator()

    channel = criar_channel()
    channel.peak = -3.0

    resultado = validator.validate(channel)

    assert any(
        issue.parameter == "Headroom"
        for issue in resultado
    )


def test_good_headroom_generates_no_issue():

    validator = criar_validator()

    channel = criar_channel()
    channel.gain = 20.0
    channel.peak = -10.0

    resultado = validator.validate(channel)

    assert not any(
        issue.parameter == "Headroom"
        for issue in resultado
    )


# ==========================================================
# Gain
# ==========================================================


def test_detects_low_gain():

    validator = criar_validator()

    channel = criar_channel()
    channel.gain = -20.0
    channel.peak = -20.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Gain muito baixo."
        for issue in resultado
    )


def test_detects_high_gain():

    validator = criar_validator()

    channel = criar_channel()
    channel.gain = 45.0
    channel.peak = -20.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Gain muito alto."
        for issue in resultado
    )


# ==========================================================
# Sinal
# ==========================================================


def test_detects_no_signal():

    validator = criar_validator()

    channel = criar_channel()
    channel.peak = -120.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Canal sem sinal."
        for issue in resultado
    )


def test_detects_low_signal():

    validator = criar_validator()

    channel = criar_channel()
    channel.peak = -70.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Sinal muito fraco."
        for issue in resultado
    )


# ==========================================================
# Correlação Gain x Peak
# ==========================================================


def test_detects_gain_peak_mismatch():

    validator = criar_validator()

    channel = criar_channel()
    channel.gain = 35.0
    channel.peak = -40.0

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Ganho elevado para um sinal muito baixo."
        for issue in resultado
    )


# ==========================================================
# Cenário saudável
# ==========================================================


def test_healthy_channel_generates_no_issues():

    validator = criar_validator()

    channel = criar_channel()
    channel.gain = 20.0
    channel.peak = -9.0

    resultado = validator.validate(channel)

    assert resultado == []



