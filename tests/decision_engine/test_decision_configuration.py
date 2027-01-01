"""
Testes para decision_configuration.py
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from src.decision_engine.decision_configuration import (
    DecisionConfiguration,
)


def test_default_values() -> None:
    """
    Deve utilizar os valores padrão.
    """

    config = DecisionConfiguration()

    assert config.minimum_confidence == 0.50
    assert config.maximum_action_parameters == 20
    assert config.allow_empty_reason is False
    assert config.enable_validation is True


def test_custom_values() -> None:
    """
    Deve armazenar corretamente valores personalizados.
    """

    config = DecisionConfiguration(
        minimum_confidence=0.80,
        maximum_action_parameters=10,
        allow_empty_reason=True,
        enable_validation=False,
    )

    assert config.minimum_confidence == 0.80
    assert config.maximum_action_parameters == 10
    assert config.allow_empty_reason is True
    assert config.enable_validation is False


def test_invalid_minimum_confidence_low() -> None:
    """
    Confidence menor que zero deve gerar erro.
    """

    with pytest.raises(ValueError):
        DecisionConfiguration(
            minimum_confidence=-0.01,
        )


def test_invalid_minimum_confidence_high() -> None:
    """
    Confidence maior que um deve gerar erro.
    """

    with pytest.raises(ValueError):
        DecisionConfiguration(
            minimum_confidence=1.01,
        )


def test_boundary_minimum_confidence_zero() -> None:
    """
    Valor zero deve ser aceito.
    """

    config = DecisionConfiguration(
        minimum_confidence=0.0,
    )

    assert config.minimum_confidence == 0.0


def test_boundary_minimum_confidence_one() -> None:
    """
    Valor um deve ser aceito.
    """

    config = DecisionConfiguration(
        minimum_confidence=1.0,
    )

    assert config.minimum_confidence == 1.0


def test_negative_maximum_action_parameters() -> None:
    """
    Quantidade negativa de parâmetros deve gerar erro.
    """

    with pytest.raises(ValueError):
        DecisionConfiguration(
            maximum_action_parameters=-1,
        )


def test_string_representation() -> None:
    """
    Verifica a representação textual.
    """

    config = DecisionConfiguration()

    assert str(config) == (
        "DecisionConfiguration("
        "minimum_confidence=0.5, "
        "maximum_action_parameters=20, "
        "allow_empty_reason=False, "
        "enable_validation=True)"
    )


def test_configuration_is_immutable() -> None:
    """
    A configuração deve ser imutável.
    """

    config = DecisionConfiguration()

    with pytest.raises(FrozenInstanceError):
        config.minimum_confidence = 0.80


def test_configuration_is_hashable() -> None:
    """
    Deve ser hashable.
    """

    config = DecisionConfiguration()

    values = {config}

    assert config in values


def test_configuration_equality() -> None:
    """
    Objetos equivalentes devem ser iguais.
    """

    c1 = DecisionConfiguration()
    c2 = DecisionConfiguration()

    assert c1 == c2


def test_configuration_inequality() -> None:
    """
    Objetos diferentes não devem ser iguais.
    """

    c1 = DecisionConfiguration()

    c2 = DecisionConfiguration(
        minimum_confidence=0.80,
    )

    assert c1 != c2


