"""
==========================================================
Audio Copilot 

test_phantom_validator.py

Testes do PhantomValidator.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.enums.validation_severity import ValidationSeverity
from ai.models.channel_config import ChannelConfig
from ai.validators.phantom_validator import PhantomValidator


# ==========================================================
# Utilitário
# ==========================================================


def criar_validator() -> PhantomValidator:
    """
    Cria uma instância do validador.
    """

    return PhantomValidator()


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

    assert validator.name == "PhantomValidator"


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
# Microfone dinâmico
# ==========================================================


def test_dynamic_microphone_with_phantom_enabled():

    validator = criar_validator()

    channel = criar_channel()
    channel.input_type = "SM58"
    channel.phantom = True

    resultado = validator.validate(channel)

    assert len(resultado) == 1

    issue = resultado[0]

    assert issue.severity == ValidationSeverity.WARNING
    assert issue.parameter == "Phantom Power"
    assert issue.problem == "Phantom ligado em microfone dinâmico."


def test_dynamic_microphone_with_phantom_disabled():

    validator = criar_validator()

    channel = criar_channel()
    channel.input_type = "SM58"
    channel.phantom = False

    resultado = validator.validate(channel)

    assert resultado == []


# ==========================================================
# Microfone condensador
# ==========================================================


def test_condenser_microphone_without_phantom():

    validator = criar_validator()

    channel = criar_channel()
    channel.input_type = "CONDENSADOR"
    channel.phantom = False

    resultado = validator.validate(channel)

    assert len(resultado) == 1

    issue = resultado[0]

    assert issue.severity == ValidationSeverity.ERROR
    assert issue.parameter == "Phantom Power"
    assert issue.problem == "Phantom desligado em microfone condensador."


def test_condenser_microphone_with_phantom():

    validator = criar_validator()

    channel = criar_channel()
    channel.input_type = "CONDENSADOR"
    channel.phantom = True

    resultado = validator.validate(channel)

    assert resultado == []


# ==========================================================
# DI Ativo
# ==========================================================


def test_active_di_without_phantom():

    validator = criar_validator()

    channel = criar_channel()
    channel.input_type = "DI ATIVO"
    channel.phantom = False

    resultado = validator.validate(channel)

    assert len(resultado) == 1

    issue = resultado[0]

    assert issue.severity == ValidationSeverity.ERROR
    assert issue.problem == "DI ativo sem Phantom Power."


def test_active_di_with_phantom():

    validator = criar_validator()

    channel = criar_channel()
    channel.input_type = "DI ATIVO"
    channel.phantom = True

    resultado = validator.validate(channel)

    assert resultado == []


# ==========================================================
# DI Passivo
# ==========================================================


def test_passive_di_with_phantom():

    validator = criar_validator()

    channel = criar_channel()
    channel.input_type = "DI PASSIVO"
    channel.phantom = True

    resultado = validator.validate(channel)

    assert len(resultado) == 1

    issue = resultado[0]

    assert issue.severity == ValidationSeverity.INFO
    assert issue.problem == "Phantom ligado em DI passivo."


def test_passive_di_without_phantom():

    validator = criar_validator()

    channel = criar_channel()
    channel.input_type = "DI PASSIVO"
    channel.phantom = False

    resultado = validator.validate(channel)

    assert resultado == []


# ==========================================================
# Equipamento desconhecido
# ==========================================================


def test_unknown_equipment_generates_no_issues():

    validator = criar_validator()

    channel = criar_channel()
    channel.input_type = "TECLADO"
    channel.phantom = False

    resultado = validator.validate(channel)

    assert resultado == []


# ==========================================================
# Reconhecimento case-insensitive
# ==========================================================


def test_input_type_is_case_insensitive():

    validator = criar_validator()

    channel = criar_channel()
    channel.input_type = "sm58"
    channel.phantom = True

    resultado = validator.validate(channel)

    assert len(resultado) == 1

    issue = resultado[0]

    assert issue.severity == ValidationSeverity.WARNING



