"""
test_safety_configuration.py

Testes unitários do módulo safety_configuration.py.
"""

from __future__ import annotations

import pytest

from src.safety_engine.safety_configuration import (
    SafetyConfiguration,
)
from src.safety_engine.safety_mode import SafetyMode


def test_default_configuration() -> None:
    """
    Deve criar a configuração padrão.
    """
    configuration = SafetyConfiguration()

    assert configuration.mode is SafetyMode.MONITORING
    assert configuration.minimum_confidence == 0.80


def test_custom_configuration() -> None:
    """
    Deve permitir configuração personalizada.
    """
    configuration = SafetyConfiguration(
        mode=SafetyMode.AUTOMATIC,
        minimum_confidence=0.95,
    )

    assert configuration.mode is SafetyMode.AUTOMATIC
    assert configuration.minimum_confidence == 0.95


def test_convert_integer_confidence_to_float() -> None:
    """
    Deve converter valores inteiros para float.
    """
    configuration = SafetyConfiguration(
        minimum_confidence=1,
    )

    assert configuration.minimum_confidence == 1.0
    assert isinstance(
        configuration.minimum_confidence,
        float,
    )


@pytest.mark.parametrize(
    "mode",
    [
        None,
        "automatic",
        1,
        object(),
    ],
)
def test_invalid_mode(
    mode: object,
) -> None:
    """
    Deve rejeitar modos inválidos.
    """
    with pytest.raises(
        TypeError,
        match="Mode must be a SafetyMode.",
    ):
        SafetyConfiguration(mode=mode)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "confidence",
    [
        None,
        "0.8",
        object(),
    ],
)
def test_invalid_confidence_type(
    confidence: object,
) -> None:
    """
    Deve rejeitar tipos inválidos para confiança.
    """
    with pytest.raises(
        TypeError,
        match="Minimum confidence must be numeric.",
    ):
        SafetyConfiguration(
            minimum_confidence=confidence,  # type: ignore[arg-type]
        )


@pytest.mark.parametrize(
    "confidence",
    [
        -0.01,
        -1.0,
        1.01,
        2.0,
    ],
)
def test_invalid_confidence_range(
    confidence: float,
) -> None:
    """
    Deve rejeitar valores fora do intervalo permitido.
    """
    with pytest.raises(
        ValueError,
        match="Minimum confidence must be between 0.0 and 1.0.",
    ):
        SafetyConfiguration(
            minimum_confidence=confidence,
        )


@pytest.mark.parametrize(
    "confidence",
    [
        0.0,
        0.25,
        0.50,
        0.80,
        1.0,
    ],
)
def test_valid_confidence_range(
    confidence: float,
) -> None:
    """
    Deve aceitar valores dentro do intervalo permitido.
    """
    configuration = SafetyConfiguration(
        minimum_confidence=confidence,
    )

    assert configuration.minimum_confidence == confidence


def test_configuration_equality() -> None:
    """
    Configurações iguais devem ser consideradas iguais.
    """
    c1 = SafetyConfiguration(
        mode=SafetyMode.AUTOMATIC,
        minimum_confidence=0.90,
    )

    c2 = SafetyConfiguration(
        mode=SafetyMode.AUTOMATIC,
        minimum_confidence=0.90,
    )

    assert c1 == c2


def test_configuration_repr() -> None:
    """
    Deve possuir representação padrão da dataclass.
    """
    configuration = SafetyConfiguration(
        mode=SafetyMode.AUTOMATIC,
        minimum_confidence=0.90,
    )

    representation = repr(configuration)

    assert "SafetyConfiguration" in representation
    assert "AUTOMATIC" in representation
    assert "0.9" in representation


