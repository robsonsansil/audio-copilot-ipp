"""
==========================================================
Audio Copilot 

test_routing_validator.py

Testes do RoutingValidator.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.enums.validation_severity import ValidationSeverity
from ai.models.channel_config import ChannelConfig
from ai.validators.routing_validator import RoutingValidator


# ==========================================================
# Utilitário
# ==========================================================


def criar_validator() -> RoutingValidator:
    return RoutingValidator()


def criar_channel() -> ChannelConfig:
    return ChannelConfig(
        number=1,
        name="Vocal",
    )


# ==========================================================
# Testes básicos
# ==========================================================


def test_validator_name():

    validator = criar_validator()

    assert validator.name == "RoutingValidator"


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
# LR
# ==========================================================


def test_channel_without_lr_generates_warning():

    validator = criar_validator()

    channel = criar_channel()
    channel.lr = False

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Canal sem envio para LR."
        for issue in resultado
    )


# ==========================================================
# Sem destino
# ==========================================================


def test_channel_without_any_destination_generates_error():

    validator = criar_validator()

    channel = criar_channel()
    channel.lr = False

    resultado = validator.validate(channel)

    assert any(
        issue.problem == "Canal sem qualquer roteamento."
        for issue in resultado
    )


# ==========================================================
# FX Return
# ==========================================================


def test_fx_return_without_lr_generates_error():

    validator = criar_validator()

    channel = criar_channel()
    channel.name = "FX Reverb"
    channel.lr = False

    resultado = validator.validate(channel)

    assert any(
        "retorno de fx" in issue.problem.lower()
        for issue in resultado
    )


def test_fx_return_with_lr_generates_no_error():

    validator = criar_validator()

    channel = criar_channel()
    channel.name = "FX Reverb"
    channel.lr = True

    resultado = validator.validate(channel)

    assert not any(
        "retorno de fx" in issue.problem.lower()
        for issue in resultado
    )


# ==========================================================
# Auxiliar
# ==========================================================


def test_channel_sent_only_to_aux_generates_info():

    validator = criar_validator()

    channel = criar_channel()
    channel.lr = False
    channel.auxes.append("AUX1")

    resultado = validator.validate(channel)

    assert any(
        "apenas para aux" in issue.problem.lower()
        for issue in resultado
    )


# ==========================================================
# Grupos
# ==========================================================


def test_invalid_group_generates_warning():

    validator = criar_validator()

    channel = criar_channel()
    channel.lr = True
    channel.groups.append("INVALIDO")

    resultado = validator.validate(channel)

    assert any(
        "grupo desconhecido" in issue.problem.lower()
        for issue in resultado
    )


def test_valid_group_generates_no_warning():

    validator = criar_validator()

    channel = criar_channel()
    channel.lr = True
    channel.groups.append("GROUP1")

    resultado = validator.validate(channel)

    assert not any(
        "grupo desconhecido" in issue.problem.lower()
        for issue in resultado
    )


# ==========================================================
# Configuração recomendada
# ==========================================================


def test_recommended_routing_configuration():

    validator = criar_validator()

    channel = criar_channel()

    channel.lr = True

    resultado = validator.validate(channel)

    assert resultado == []


# ==========================================================
# Severidades
# ==========================================================


def test_issue_severities():

    validator = criar_validator()

    channel = criar_channel()
    channel.lr = False

    resultado = validator.validate(channel)

    severidades = {
        issue.problem: issue.severity
        for issue in resultado
    }

    assert (
        severidades["Canal sem envio para LR."]
        == ValidationSeverity.WARNING
    )

    assert (
        severidades["Canal sem qualquer roteamento."]
        == ValidationSeverity.ERROR
    )


def test_invalid_group_severity():

    validator = criar_validator()

    channel = criar_channel()

    channel.lr = True
    channel.groups.append("INVALIDO")

    resultado = validator.validate(channel)

    issue = next(
        issue
        for issue in resultado
        if issue.problem == "Grupo desconhecido."
    )

    assert issue.severity == ValidationSeverity.WARNING



