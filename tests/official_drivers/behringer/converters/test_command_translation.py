"""
Tests for Behringer command translation.
"""

from src.official_drivers.behringer.converters.command_translation import (
    BehringerCommandTranslation,
)


def test_translation_starts_empty():
    """Valida o estado inicial do tradutor."""

    translation = BehringerCommandTranslation()

    assert translation.count == 0
    assert translation.translations == {}


def test_register_translation():
    """Valida o registro de uma tradução."""

    translation = BehringerCommandTranslation()

    translation.register(
        "set_gain",
        "/ch/01/preamp/gain",
    )

    assert translation.count == 1
    assert (
        translation.translate("set_gain")
        == "/ch/01/preamp/gain"
    )
    assert translation.contains("set_gain") is True


def test_register_overwrites_translation():
    """Valida substituição de uma tradução existente."""

    translation = BehringerCommandTranslation()

    translation.register(
        "mute",
        "/old/command",
    )

    translation.register(
        "mute",
        "/new/command",
    )

    assert translation.count == 1
    assert (
        translation.translate("mute")
        == "/new/command"
    )


def test_unregister_translation():
    """Valida remoção de uma tradução."""

    translation = BehringerCommandTranslation()

    translation.register(
        "mute",
        "/ch/01/mix/on",
    )

    translation.unregister("mute")

    assert translation.count == 0
    assert translation.translate("mute") is None
    assert translation.contains("mute") is False


def test_unregister_unknown_translation():
    """Remover tradução inexistente não deve gerar erro."""

    translation = BehringerCommandTranslation()

    translation.unregister("unknown")

    assert translation.count == 0


def test_translate_unknown_command():
    """Valida tradução de comando inexistente."""

    translation = BehringerCommandTranslation()

    assert translation.translate("unknown") is None


def test_contains_existing_translation():
    """Valida contains para tradução existente."""

    translation = BehringerCommandTranslation()

    translation.register(
        "pan",
        "/ch/01/mix/pan",
    )

    assert translation.contains("pan") is True


def test_contains_unknown_translation():
    """Valida contains para tradução inexistente."""

    translation = BehringerCommandTranslation()

    assert translation.contains("pan") is False


def test_clear_translations():
    """Valida limpeza das traduções."""

    translation = BehringerCommandTranslation()

    translation.register("gain", "/gain")
    translation.register("mute", "/mute")

    translation.clear()

    assert translation.count == 0
    assert translation.translations == {}


def test_count_property():
    """Valida a propriedade count."""

    translation = BehringerCommandTranslation()

    assert translation.count == 0

    translation.register("gain", "/gain")
    assert translation.count == 1

    translation.register("mute", "/mute")
    assert translation.count == 2

    translation.unregister("gain")
    assert translation.count == 1
