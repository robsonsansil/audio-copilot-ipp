"""
Audio Copilot

Official Driver Plugin
Waves

LV1 console tests.
"""

from src.official_drivers.waves.emotion_lv1.lv1 import (
    LV1,
)


def test_default_values() -> None:
    """
    Deve criar o modelo com os valores padrão.
    """

    console = LV1()

    assert console.manufacturer == "Waves"
    assert console.family == "eMotion LV1"
    assert console.model == "LV1"


def test_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    console = LV1()

    assert console.model_name() == "LV1"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo é suportado.
    """

    console = LV1()

    assert console.supports_model() is True


def test_repr() -> None:
    """
    Deve gerar representação textual.
    """

    console = LV1()

    assert repr(console) == (
        "LV1("
        "manufacturer='Waves', "
        "family='eMotion LV1', "
        "model='LV1')"
    )

