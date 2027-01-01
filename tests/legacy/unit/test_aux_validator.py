"""
==========================================================
Audio Copilot 

test_aux_validator.py

Testes do AuxValidator.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.models.aux_config import AuxConfig
from ai.models.channel_config import ChannelConfig
from ai.validators.aux_validator import AuxValidator


# ==========================================================
# Utilitário
# ==========================================================


def criar_validator() -> AuxValidator:
    return AuxValidator()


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

    assert validator.name == "AuxValidator"


def test_channel_disabled_returns_empty_list():

    validator = criar_validator()

    canal = criar_canal()
    canal.enabled = False

    resultado = validator.validate(canal)

    assert resultado == []


def test_channel_without_aux_returns_empty_list():

    validator = criar_validator()

    canal = criar_canal()

    resultado = validator.validate(canal)

    assert resultado == []


def test_aux_level_too_high():

    validator = criar_validator()

    canal = criar_canal()

    canal.auxes.append(
        AuxConfig(
            number=1,
            name="Monitor",
            level=8.0,
        )
    )

    resultado = validator.validate(canal)

    assert any(
        "muito elevado" in issue.problem.lower()
        for issue in resultado
    )


def test_aux_level_too_low():

    validator = criar_validator()

    canal = criar_canal()

    canal.auxes.append(
        AuxConfig(
            number=1,
            name="Monitor",
            level=-70.0,
        )
    )

    resultado = validator.validate(canal)

    assert len(resultado) == 1
    assert "muito baixo" in resultado[0].problem.lower()


def test_aux_clipping():

    validator = criar_validator()

    canal = criar_canal()

    canal.auxes.append(
        AuxConfig(
            number=1,
            name="Monitor",
            level=0.0,
        )
    )

    resultado = validator.validate(canal)

    assert any(
        "clipping" in issue.problem.lower()
        for issue in resultado
    )


def test_aux_muted():

    validator = criar_validator()

    canal = criar_canal()

    canal.auxes.append(
        AuxConfig(
            number=1,
            name="Monitor",
            mute=True,
        )
    )

    resultado = validator.validate(canal)

    assert any(
        "mute" in issue.problem.lower()
        for issue in resultado
    )


def test_aux_with_normal_configuration():

    validator = criar_validator()

    canal = criar_canal()

    canal.auxes.append(
        AuxConfig(
            number=1,
            name="Monitor",
            level=-10.0,
            mute=False,
        )
    )

    resultado = validator.validate(canal)

    assert resultado == []


def test_validate_multiple_times():

    validator = criar_validator()

    canal = criar_canal()

    canal.auxes.append(
        AuxConfig(
            number=1,
            name="Monitor",
        )
    )

    r1 = validator.validate(canal)
    r2 = validator.validate(canal)

    assert isinstance(r1, list)
    assert isinstance(r2, list)
    assert r1 == r2



