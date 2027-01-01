"""
==========================================================
Audio Copilot 

test_fx_validator.py

Testes do FXValidator.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.models.channel_config import ChannelConfig
from ai.models.fx_config import FXConfig
from ai.validators.fx_validator import FXValidator


# ==========================================================
# Utilitário
# ==========================================================


def criar_validator() -> FXValidator:
    return FXValidator()


def criar_canal() -> ChannelConfig:
    return ChannelConfig(
        number=1,
        name="Vocal",
    )


# ==========================================================
# Testes
# ==========================================================


def test_validator_name():

    validator = criar_validator()

    assert validator.name == "FXValidator"


def test_channel_disabled_returns_empty_list():

    validator = criar_validator()

    canal = criar_canal()
    canal.enabled = False

    resultado = validator.validate(canal)

    assert resultado == []


def test_channel_without_fx_returns_empty_list():

    validator = criar_validator()

    canal = criar_canal()

    resultado = validator.validate(canal)

    assert resultado == []


def test_fx_level_too_high():

    validator = criar_validator()

    canal = criar_canal()

    fx = FXConfig(
        number=1,
        name="Reverb",
    )

    fx.send_level = 8.0

    canal.fxs.append(fx)

    resultado = validator.validate(canal)

    assert any(
        "muito elevado" in issue.problem.lower()
        for issue in resultado
    )


def test_fx_level_too_low():

    validator = criar_validator()

    canal = criar_canal()

    fx = FXConfig(
        number=1,
        name="Reverb",
    )

    fx.send_level = -70.0

    canal.fxs.append(fx)

    resultado = validator.validate(canal)

    assert any(
        "muito baixo" in issue.problem.lower()
        for issue in resultado
    )


def test_fx_clipping():

    validator = criar_validator()

    canal = criar_canal()

    fx = FXConfig(
        number=1,
        name="Reverb",
    )

    fx.send_level = 0.0

    canal.fxs.append(fx)

    resultado = validator.validate(canal)

    assert any(
        "clipping" in issue.problem.lower()
        for issue in resultado
    )


def test_fx_muted():

    validator = criar_validator()

    canal = criar_canal()

    fx = FXConfig(
        number=1,
        name="Reverb",
    )

    fx.mute = True

    canal.fxs.append(fx)

    resultado = validator.validate(canal)

    assert any(
        "mute" in issue.problem.lower()
        for issue in resultado
    )


def test_fx_sent_to_monitor():

    validator = criar_validator()

    canal = criar_canal()

    fx = FXConfig(
        number=1,
        name="Reverb",
    )

    fx.send_to_monitor = True

    canal.fxs.append(fx)

    resultado = validator.validate(canal)

    assert any(
        "monitor" in issue.problem.lower()
        for issue in resultado
    )


def test_fx_normal_configuration():

    validator = criar_validator()

    canal = criar_canal()

    fx = FXConfig(
        number=1,
        name="Reverb",
    )

    fx.send_level = -10.0
    fx.mute = False

    canal.fxs.append(fx)

    resultado = validator.validate(canal)

    assert resultado == []


def test_validate_multiple_times():

    validator = criar_validator()

    canal = criar_canal()

    fx = FXConfig(
        number=1,
        name="Reverb",
    )

    canal.fxs.append(fx)

    r1 = validator.validate(canal)
    r2 = validator.validate(canal)

    assert isinstance(r1, list)
    assert isinstance(r2, list)
    assert r1 == r2



