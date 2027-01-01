"""
Audio Copilot

Official Driver Plugin
Waves

eMotion LV1 console tests.
"""

from src.official_drivers.waves.emotion_lv1.emotion_lv1 import (
    EMotionLV1,
)


def test_default_values() -> None:
    """
    Deve criar o modelo com os valores padrão.
    """

    console = EMotionLV1()

    assert console.manufacturer == "Waves"
    assert console.family == "eMotion LV1"
    assert console.model == "eMotion LV1"


def test_model_name() -> None:
    """
    Deve retornar o nome do modelo.
    """

    console = EMotionLV1()

    assert console.model_name() == "eMotion LV1"


def test_supports_model() -> None:
    """
    Deve indicar que o modelo é suportado.
    """

    console = EMotionLV1()

    assert console.supports_model() is True


def test_repr() -> None:
    """
    Deve gerar representação textual.
    """

    console = EMotionLV1()

    assert repr(console) == (
        "EMotionLV1("
        "manufacturer='Waves', "
        "family='eMotion LV1', "
        "model='eMotion LV1')"
    )

