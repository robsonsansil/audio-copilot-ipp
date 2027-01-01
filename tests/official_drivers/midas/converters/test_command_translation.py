"""
Tests for Midas command translation.
"""

from src.official_drivers.midas.converters.command_translation import (
    MidasCommandTranslation,
)


def test_register_translation() -> None:
    """
    Deve registrar uma tradução.
    """

    translator = MidasCommandTranslation()

    translator.register(
        "mute",
        "/ch/01/mix/on",
    )

    assert translator.contains("mute")
    assert translator.translation_count == 1


def test_unregister_translation() -> None:
    """
    Deve remover uma tradução registrada.
    """

    translator = MidasCommandTranslation()

    translator.register(
        "mute",
        "/ch/01/mix/on",
    )

    translator.unregister("mute")

    assert not translator.contains("mute")
    assert translator.translation_count == 0


def test_translate_registered_command() -> None:
    """
    Deve retornar a tradução registrada.
    """

    translator = MidasCommandTranslation()

    translator.register(
        "gain",
        "/headamp/01/gain",
    )

    assert (
        translator.translate("gain")
        == "/headamp/01/gain"
    )


def test_translate_unknown_command() -> None:
    """
    Deve retornar o próprio comando quando não existir
    tradução.
    """

    translator = MidasCommandTranslation()

    assert (
        translator.translate("phantom")
        == "phantom"
    )


def test_clear_translations() -> None:
    """
    Deve remover todas as traduções.
    """

    translator = MidasCommandTranslation()

    translator.register(
        "mute",
        "/ch/01/mix/on",
    )
    translator.register(
        "gain",
        "/headamp/01/gain",
    )

    translator.clear()

    assert translator.translation_count == 0
    assert not translator.contains("mute")
    assert not translator.contains("gain")


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    translator = MidasCommandTranslation()

    text = repr(translator)

    assert "MidasCommandTranslation" in text
    assert "translations=0" in text
